"""Interactive setup tool for Gemini Web Google AI Pro automation.

1. Opens a visible Chrome browser with your persistent automation profile.
2. Lets you log in to your Google Account (AI Pro / Gemini Advanced) once.
3. Automatically sets up the 11 specialized Gems on gemini.google.com and saves their URLs.
"""

from __future__ import annotations

import json
import logging
import sys
import time
from pathlib import Path

# Add project root to sys.path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.config import ROOT_DIR
from src.gemini_web_engine import GEMINI_PROFILE_DIR, GEM_MAPPING_FILE, load_web_gem_mappings, save_web_gem_mappings
from src.gems import list_gems

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("setup_web_gems")


def main() -> None:
    from playwright.sync_api import sync_playwright

    GEMINI_PROFILE_DIR.mkdir(parents=True, exist_ok=True)
    all_gems = list_gems(include_master=False)
    existing_mappings = load_web_gem_mappings()

    print("\n" + "=" * 70)
    print("  GEMINI WEB (GOOGLE AI PRO) SETUP & GEM CREATOR")
    print("=" * 70)
    print(f"Profile directory: {GEMINI_PROFILE_DIR}")
    print("Launching visible Chrome...")
    print("👉 If you are not logged in, please sign into your Google AI Pro account.")
    print("=" * 70 + "\n")

    with sync_playwright() as p:
        try:
            context = p.chromium.launch_persistent_context(
                str(GEMINI_PROFILE_DIR),
                channel="chrome",
                headless=False,
                viewport={"width": 1366, "height": 900},
                args=["--disable-blink-features=AutomationControlled"],
            )
        except Exception as exc:
            logger.warning("Could not launch system Chrome (%s); falling back to bundled Chromium", exc)
            context = p.chromium.launch_persistent_context(
                str(GEMINI_PROFILE_DIR),
                headless=False,
                viewport={"width": 1366, "height": 900},
                args=["--disable-blink-features=AutomationControlled"],
            )

        page = context.new_page()
        page.goto("https://gemini.google.com/app", wait_until="domcontentloaded")

        print("Checking Google session...")
        # Give user time if 2FA or sign in is needed
        while True:
            current_url = page.url
            if "accounts.google.com" in current_url:
                print("⏳ Waiting for you to complete Google login in the browser window...")
                time.sleep(4)
                continue
            if page.locator("text='Sign in'").is_visible():
                print("⏳ Please click 'Sign in' in the browser window...")
                time.sleep(4)
                continue
            break

        print("\n✅ Successfully authenticated with Google Gemini Web!")
        print("Your Google AI Pro session is ready on gemini.google.com/app.")
        page.wait_for_timeout(2000)

        # Ask if user wants to auto-create missing Gems
        print(f"\nThere are {len(all_gems)} institutional Gems defined in the app:")
        for idx, g in enumerate(all_gems, start=1):
            status = "✅ mapped" if g.id in existing_mappings else "⚪ ready via app prompt"
            print(f"  {idx}. {g.name} ({status})")

        print("\n💡 NOTE: You can run research immediately via Gemini Web! The app automatically injects")
        print("   the specialized analyst persona, SEC filings, and financial metrics into the prompt.")
        print("\nPress Enter to finish setup, or type 'gems' to open Gem Manager in the browser...")
        choice = input("Choice [Enter/gems]: ").strip().lower()
        if choice != "gems":
            print("Finished setup.")
            try:
                context.close()
            except Exception:
                pass
            return

        for idx, gem in enumerate(all_gems, start=1):
            if gem.id in existing_mappings:
                print(f"[{idx}/{len(all_gems)}] Already mapped: {gem.name} -> {existing_mappings[gem.id]}")
                continue

            print(f"[{idx}/{len(all_gems)}] Creating Gem: {gem.name}…")
            try:
                page.goto("https://gemini.google.com/gems", wait_until="networkidle")
                page.wait_for_timeout(2000)

                # Click "New Gem"
                new_btn = page.locator("button:has-text('New Gem'), a:has-text('New Gem'), [aria-label*='New Gem'], [aria-label*='Create Gem']").first
                if not new_btn.is_visible():
                    # Direct navigation if button is hard to match
                    page.goto("https://gemini.google.com/gem/new", wait_until="networkidle")
                else:
                    new_btn.click()

                page.wait_for_timeout(2000)

                # Fill Name
                name_input = page.locator("input[type='text'], [aria-label*='Name']").first
                name_input.wait_for(state="visible", timeout=15000)
                name_input.fill(f"{gem.name}")

                # Fill Instructions
                inst_input = page.locator("textarea, div[contenteditable='true']").first
                inst_input.click()
                inst_input.fill(gem.system_instruction)

                page.wait_for_timeout(1000)

                # Save Gem
                save_btn = page.locator("button:has-text('Save'), button:has-text('Create')").first
                save_btn.click()
                page.wait_for_timeout(3000)

                gem_url = page.url
                if "/gem/" in gem_url and not gem_url.endswith("/new"):
                    existing_mappings[gem.id] = gem_url
                    save_web_gem_mappings(existing_mappings)
                    print(f"  ✅ Created! URL: {gem_url}")
                else:
                    print(f"  ⚠️ Could not confirm URL (current: {gem_url})")

            except Exception as exc:
                print(f"  ❌ Error creating {gem.name}: {exc}")

        print("\n" + "=" * 70)
        print("  SETUP COMPLETE! Saved mappings to data/gemini_web_gems.json")
        print("=" * 70)
        try:
            context.close()
        except Exception:
            pass


if __name__ == "__main__":
    main()
