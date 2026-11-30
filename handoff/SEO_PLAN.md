# SEO plan: 20 microsites for jidearowolo.com

Written 29 Nov 2026. The pages live inside the main site as folders (for example `https://www.jidearowolo.com/gospel-singer-london/`), use the same design, and link to the booking page. A hub page, `/hire-jide/`, links to all 20 and is linked from every footer.

## What was built

| # | Page | Main topic | Group |
|---|------|-----------|-------|
| 1 | `/afro-pop-artist-london/` | Afro pop artist in London | music |
| 2 | `/gospel-singer-london/` | Gospel singer in London | music |
| 3 | `/afro-gospel-music-uk/` | Afro gospel music in the UK | music |
| 4 | `/yoruba-gospel-music/` | Yoruba gospel music | music |
| 5 | `/worship-leader-for-hire-uk/` | Worship leader for hire in the UK | events |
| 6 | `/guest-music-minister-uk/` | Guest music minister in the UK | events |
| 7 | `/book-gospel-artist-for-concert/` | Book a gospel artist for your concert | events |
| 8 | `/church-event-music-london/` | Music for church events in London | events |
| 9 | `/conference-worship-music/` | Worship and music for conferences | events |
| 10 | `/praise-and-worship-workshops/` | Praise and worship workshops | teaching |
| 11 | `/church-sound-management-training/` | Church sound management training | teaching |
| 12 | `/choir-training-seminars/` | Choir training seminars | teaching |
| 13 | `/piano-lessons-london/` | Piano lessons in London | teaching |
| 14 | `/abrsm-piano-exam-preparation/` | ABRSM piano exam preparation | teaching |
| 15 | `/music-producer-london/` | Music producer in London | production |
| 16 | `/songwriter-for-hire/` | Songwriter for hire | production |
| 17 | `/jingles-and-signature-tunes/` | Jingles and signature tunes | production |
| 18 | `/music-mentor-for-new-artists/` | A music mentor for new artists | production |
| 19 | `/wedding-pianist-and-singer-london/` | Wedding pianist and singer in London | private |
| 20 | `/dinner-and-hotel-pianist-london/` | Dinner and hotel pianist in London | private |

Each page has: a unique title and description, a breadcrumb, one H1, a short intro, a section about Jide, three "what to expect" cards, three questions and answers, links to three related pages and the hub, and a booking call to action. Each page also carries structured data (Person, Service, Breadcrumb) and a canonical address on `www.jidearowolo.com`. `sitemap.xml` lists all 26 addresses (5 main pages, the hub and the 20 pages).

## Rules followed so the pages stay honest and useful

- Every fact comes from Jide's CV, his corrections or the existing site. No prices, reviews, ratings, awards or availability are stated.
- Pages differ by service, genre or occasion, not by swapping city names. Dozens of near-identical "[service] in [town]" pages are treated by Google as doorway pages, so they were avoided. Only London is used as a place, because that is where Jide is based.
- Brand and client names from the CV (airline, shipping company, bank) are not named, because the client has not confirmed permission.
- Weddings, dinner and hotel playing, lessons, workshops, production, songwriting and mentoring were confirmed by the client as current services (29 Nov 2026). Details such as lesson format and travel limits are not stated; the pages invite an enquiry instead.

## Keywords: what is and is not known

The target phrases are chosen from Jide's profile (genre, services, location). **Search volumes have not been measured**, so none are quoted. Google Search Console, once data arrives, is the real source: it shows which searches the site appears for and how often.

## Launch steps (Google Search Console)

1. Deploy. The pages are plain files in the repository, so pushing to `main` and redeploying on Coolify publishes them. Open a few, such as `/hire-jide/` and `/gospel-singer-london/`, to check they load.
2. Go to search.google.com/search-console and sign in with the Google account that should own the data.
3. Add a property. Choose **Domain** and enter `jidearowolo.com`. This covers `www`, non-`www` and both http and https. Google gives a TXT record. Add it at the domain's DNS settings, wait a few minutes, then press Verify. If DNS access is a problem, choose **URL prefix** with `https://www.jidearowolo.com/` and verify with an HTML tag. Send the tag to the developer to add to the home page head.
4. In **Sitemaps**, enter `sitemap.xml` and submit. Expect "Success" and 26 discovered pages.
5. In **URL inspection**, paste `https://www.jidearowolo.com/hire-jide/` and press **Request indexing**. Repeat for the 4 or 5 most important pages. Do not request all 26; the sitemap and internal links cover the rest.
6. Make sure the site answers on one main address. Canonical tags point to `www`. Set the non-`www` address to redirect to `www` (or the other way round and change the canonicals).

## What to check and when

- **After 1 week:** Pages report: how many are indexed, and any "Discovered, currently not indexed" notes.
- **After 4 weeks:** Performance report: which searches show impressions. Pages with impressions but few clicks need a better title or description. Pages with no impressions need stronger content or more links to them.
- **After 8 weeks:** Keep pages that earn impressions and improve them with real material (photos from events, a short video, a genuine testimonial with permission). Merge or remove pages that earn nothing rather than adding more of the same.
- Do not add pages beyond this set until the first set shows results.

## Strengthening the pages with real content (client to supply)

- Photos and short videos from real events, with captions and permission.
- Quotes from people Jide has worked with, with written permission.
- Dates and places he has performed recently.
- Lesson format and areas covered, travel range, typical lead time. These would let the answers be more specific.

## UK city pages (added 30 Nov 2026)

The client asked for pages using major UK cities as keywords, and chose 20 or more pages over the plan's advice to wait. **This goes against the rule above ("do not add pages beyond this set until the first set shows results") and carries real risk.** Google's spam policies name "pages targeted at specific regions or cities that funnel users to one page" as doorway abuse. Google publishes no safe number of pages, so the count (20) is a judgement, not a threshold.

**What was built:** 20 pages at `/gospel-singer-<city>/` (Manchester, Leeds, Liverpool, Sheffield, York, Newcastle, Birmingham, Nottingham, Leicester, Coventry, Bristol, Southampton, Portsmouth, Brighton, Norwich, Plymouth, Cardiff, Swansea, Edinburgh, Glasgow) and a hub at `/gospel-singer-uk/`. The hub is linked from `/hire-jide/`, not from the site footer. All are in `sitemap.xml` (47 addresses in total). Belfast is left out: there is no train from London and no travel time was verified.

**How the risk was reduced:**
- One service only (gospel singer and worship leader), which is the best-supported part of Jide's CV.
- Each page carries checkable local facts: fastest train time from London, arrival station and London terminal, straight-line miles, a fact about the city, three nearby places, and planning advice that differs for short, medium and long journeys.
- A different true fact from Jide's CV (already published on the first 20 pages) is rotated onto each page, and so is one of three FAQs.
- Nothing says Jide has performed in any city. Each city has an empty `performed` field in `cities_data.py`. **Fill it in only after Jide confirms** what he did and roughly when, then rebuild. This is the most valuable improvement available: real local history is what separates these pages from doorway pages.
- No prices, reviews, ratings or availability claims.

**Measured overlap:** with city names masked, the pages share on average 52% of their 5-word phrases (worst pair 78%, and 10 of 190 pairs are above 70%). They are still more templated than the first 20 pages. Real local content is the only honest way to lower this further.

**Facts to re-check:** rail times came from Trainline, Visit London and Transport for Wales pages on 30 Nov 2026 and are rounded. Timetables change.

**What to watch in Search Console:** after 2 to 4 weeks, check the Pages report. Many "Crawled - currently not indexed" notes on city pages mean Google sees them as thin. In that case, keep the 5 to 8 pages that get impressions and remove the rest, or merge them into the hub. A manual action or a drop on the main pages is the sign to remove all city pages.

Regenerate with `python3 handoff/build_microsites.py` (it builds the 20 microsites, the hubs and the city pages together, and rewrites the sitemap).

## Regenerating the pages

Edit `handoff/microsites_data.py`, then run `python3 handoff/build_prototype.py` (only if the main pages changed) followed by `python3 handoff/build_microsites.py`. The microsite script copies the header, footer and booking bar from `story.html`, so run it after the main pages are built.
