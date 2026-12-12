

"""LinkedIn jobs scraper.

This script:
1. Opens a LinkedIn jobs search page.
2. Iterates through left-panel job cards on each page.
3. Opens each listing and captures the right-panel job content.
4. Saves one .txt file per job.
5. Moves through pagination using the "Next" control.

Requirements:
	pip install playwright
	playwright install chromium

Usage example:
	python linkedin.py --pages 3 --headless false
	python linkedin.py --pages 3 --headless false --output-dir linkedin_jobs_output --profile-dir ~/.linkedin-playwright-profile
"""

from __future__ import annotations

import argparse
import importlib
import re
import time
from pathlib import Path
from typing import Optional

LINKEDIN_JOBS_URL = (
	"https://www.linkedin.com/jobs/search-results/?currentJobId=4432752970&"
	"eBP=CwEAAAGgWJwdJg2G8-lGhfzDDS6zDMr1v9HbD2_KT7SkPCZRq4RPX7qoZ_JvOw2dR2Tf"
	"VTBF-lipAbjPK7b1h3Y-OHvjkRL9J1b0w-j0Yyt0Md-geRW-boyMefD2aKo38ishq00mAH"
	"HO7UkUhA1oyNuqyP--X6G3aAYt5h_8Jc9wMZ9rCZGS4Z-37z4yi8gg52t1ApvHGL2n2a0pe"
	"cBPAZBeEDP1R7O9oIwQ4NU3-MasummUuBvarIhWk2bG66ijLr--026SKsWlWnt1ctaO_H76"
	"-AxuJAALAuyNkXoCa0-JaIUtASnm6gTV_cxhvNyjkbQtH3shNnI4CCbxwXqzOIYK35DK9kA"
	"LBkao4ouNO0-fQcnRW5gxmKtn4oWD-LqM_D-j_kte9Hk_JuGdu8EJo0FrpzuMy71gIchJJo"
	"dwZJsTup3_Hy-sMpVqOBKUYQxF5MwgcAO3RWxQj7I6q2E&refId=r%2FrlRwPubaFqOpfmwW"
	"WWMQ%3D%3D&trackingId=gipz80H78wRnSkeckEzNsQ%3D%3D&keywords=ai%20engineer&"
	"origin=JOBS_HOME_SEARCH_BUTTON"
)


LEFT_JOB_CARD_SELECTORS = [
	"ul.jobs-search__results-list li",
	"ul.jobs-search-results__list li",
	"li.jobs-search-results__list-item",
]

DETAIL_PANEL_SELECTORS = [
	"div.jobs-search__job-details",
	"div.jobs-details",
	"main",
]

DESCRIPTION_SELECTORS = [
	"div.jobs-description",
	"div#job-details",
	"div.jobs-box__html-content",
	"div.jobs-description-content__text",
]


class DetailsTimeoutError(RuntimeError):
	"""Raised when the job details panel does not load in time."""


def str_to_bool(value: str) -> bool:
	return value.strip().lower() in {"1", "true", "yes", "y", "on"}


def clean_filename(value: str) -> str:
	clean = re.sub(r"[^A-Za-z0-9._ -]+", "_", value)
	clean = re.sub(r"\s+", " ", clean).strip()
	return clean[:140] if clean else "job"


def first_non_empty_text(page, selectors: list[str]) -> str:
	for selector in selectors:
		loc = page.locator(selector).first
		if loc.count() == 0:
			continue
		text = loc.inner_text().strip()
		if text:
			return text
	return ""


def wait_for_job_details(page, timeout_ms: int = 15000) -> None:
	start = time.time()
	while (time.time() - start) * 1000 < timeout_ms:
		description = first_non_empty_text(page, DESCRIPTION_SELECTORS)
		if description:
			return
		page.wait_for_timeout(350)
	raise DetailsTimeoutError("Timed out waiting for job details content.")


def get_meta_text(card, selector: str) -> str:
	node = card.locator(selector).first
	if node.count() == 0:
		return ""
	return node.inner_text().strip()


def extract_job_id(card, href: str) -> str:
	attrs = [
		card.get_attribute("data-occludable-job-id"),
		card.get_attribute("data-job-id"),
		card.get_attribute("data-entity-urn"),
	]
	for item in attrs:
		if item:
			match = re.search(r"(\d{6,})", item)
			if match:
				return match.group(1)
	match = re.search(r"currentJobId=(\d+)", href or "")
	if match:
		return match.group(1)
	match = re.search(r"/(\d{6,})", href or "")
	if match:
		return match.group(1)
	return str(int(time.time() * 1000))


def get_job_cards(page):
	for selector in LEFT_JOB_CARD_SELECTORS:
		cards = page.locator(selector)
		if cards.count() > 0:
			return cards
	return page.locator("li")


def write_job_file(
	output_dir: Path,
	page_no: int,
	seq_no: int,
	job_id: str,
	title: str,
	company: str,
	location: str,
	url: str,
	full_text: str,
) -> Path:
	name = clean_filename(f"p{page_no:03d}_{seq_no:03d}_{job_id}_{title}")
	file_path = output_dir / f"{name}.txt"
	body = [
		f"Job ID: {job_id}",
		f"Title: {title}",
		f"Company: {company}",
		f"Location: {location}",
		f"URL: {url}",
		"",
		"===== FULL JOB CONTENT =====",
		full_text,
		"",
	]
	file_path.write_text("\n".join(body), encoding="utf-8")
	return file_path


def click_next_page(page) -> bool:
	next_selectors = [
		"button[aria-label*='Next']",
		"button[aria-label*='next']",
		"button.jobs-search-pagination__button--next",
	]

	for selector in next_selectors:
		btn = page.locator(selector).first
		if btn.count() == 0:
			continue
		if btn.is_disabled():
			return False
		btn.click()
		page.wait_for_load_state("networkidle")
		page.wait_for_timeout(1200)
		return True
	return False


def maybe_wait_for_login(page) -> None:
	if "login" in page.url or "checkpoint" in page.url:
		print("Please complete LinkedIn login in the opened browser.")
		input("After login and jobs page is visible, press Enter to continue...")
		page.wait_for_load_state("networkidle")


def scrape_jobs(
	url: str,
	pages: int,
	output_dir: Path,
	headless: bool,
	profile_dir: Optional[Path],
) -> None:
	try:
		sync_api = importlib.import_module("playwright.sync_api")
	except ModuleNotFoundError as exc:
		raise RuntimeError(
			"Playwright is not installed. Run: pip install playwright && playwright install chromium"
		) from exc

	sync_playwright = sync_api.sync_playwright

	output_dir.mkdir(parents=True, exist_ok=True)
	seen_ids: set[str] = set()

	with sync_playwright() as p:
		if profile_dir is not None:
			context = p.chromium.launch_persistent_context(
				user_data_dir=str(profile_dir),
				headless=headless,
				viewport={"width": 1440, "height": 400},
			)
			page = context.new_page()
		else:
			browser = p.chromium.launch(headless=headless)
			context = browser.new_context(viewport={"width": 1440, "height": 400})
			page = context.new_page()

		page.goto(url, wait_until="domcontentloaded")
		page.wait_for_load_state("networkidle")
		maybe_wait_for_login(page)
		page.wait_for_timeout(30000)

		total_written = 0

		for page_no in range(1, pages + 1):
			print(f"\n[Page {page_no}] Scanning listings...")
			cards = get_job_cards(page)
			count = cards.count()
			if count == 0:
				print("No job cards found on this page.")
				break

			for idx in range(count):
				cards = get_job_cards(page)
				card = cards.nth(idx)

				try:
					card.scroll_into_view_if_needed()
					page.wait_for_timeout(250)
				except Exception:
					pass

				title = get_meta_text(card, "strong") or get_meta_text(card, "h3") or "Unknown"
				company = (
					get_meta_text(card, ".artdeco-entity-lockup__subtitle")
					or get_meta_text(card, "h4")
					or "Unknown"
				)
				location = (
					get_meta_text(card, ".artdeco-entity-lockup__caption")
					or get_meta_text(card, ".job-search-card__location")
					or "Unknown"
				)

				link = card.locator("a[href*='/jobs/view/']").first
				href = link.get_attribute("href") if link.count() else ""
				job_id = extract_job_id(card, href or "")

				if job_id in seen_ids:
					continue

				clickable = link if link.count() else card
				try:
					clickable.click()
				except Exception:
					try:
						card.click()
					except Exception as exc:
						print(f"  - Skip card {idx + 1}: click failed ({exc})")
						continue

				try:
					wait_for_job_details(page)
				except DetailsTimeoutError:
					print(f"  - Skip card {idx + 1}: details did not load")
					continue

				panel_text = first_non_empty_text(page, DETAIL_PANEL_SELECTORS)
				description_text = first_non_empty_text(page, DESCRIPTION_SELECTORS)
				full_text = description_text or panel_text
				if not full_text:
					print(f"  - Skip card {idx + 1}: empty details")
					continue

				page_url = page.url
				file_path = write_job_file(
					output_dir=output_dir,
					page_no=page_no,
					seq_no=idx + 1,
					job_id=job_id,
					title=title,
					company=company,
					location=location,
					url=page_url,
					full_text=full_text,
				)

				seen_ids.add(job_id)
				total_written += 1
				print(f"  - Saved: {file_path.name}")

			if page_no < pages:
				moved = click_next_page(page)
				if not moved:
					print("No more pages available.")
					break

		print(f"\nCompleted. Wrote {total_written} job files to: {output_dir}")
		context.close()


def build_arg_parser() -> argparse.ArgumentParser:
	parser = argparse.ArgumentParser(description="Scrape LinkedIn jobs into one txt file per job.")
	parser.add_argument("--url", default=LINKEDIN_JOBS_URL, help="LinkedIn jobs search URL")
	parser.add_argument("--pages", type=int, default=1, help="Number of result pages to crawl")
	parser.add_argument(
		"--output-dir",
		default="linkedin_jobs_output",
		help="Directory where job txt files are written",
	)
	parser.add_argument(
		"--headless",
		default="false",
		help="true/false. Use false for manual login if needed",
	)
	parser.add_argument(
		"--profile-dir",
		default="",
		help="Optional Chromium profile directory to persist LinkedIn login session",
	)
	return parser


def main() -> None:
	parser = build_arg_parser()
	args = parser.parse_args()

	pages = max(1, args.pages)
	output_dir = Path(args.output_dir).expanduser().resolve()
	headless = str_to_bool(args.headless)
	profile_dir = Path(args.profile_dir).expanduser().resolve() if args.profile_dir else None

	scrape_jobs(
		url=args.url,
		pages=pages,
		output_dir=output_dir,
		headless=headless,
		profile_dir=profile_dir,
	)


if __name__ == "__main__":
	main()

