# Photo use log: every photo goes out only once

Rule (Ghazi, 10 Dec 2026): never use the same photo in two posts. Before you put a photo on a carousel, Reel or GBP card, check this list.
After a post is scheduled, add one row per photo (newest at the bottom).
Check: `python3 toolkit/photo_check.py carousels/<date>/<name>/slides.json` prints USED for any photo already in this list.
Photo ID = `gbp-NNN` for MQ photos (`photos/mq/gbp/`) or the file name without `.jpg` and without `-crop` for stock photos (`photos/stock/`). Crops and edits of a photo count as the same photo.
Reel frames used as GBP cards are not photos and are not listed.

| Photo ID | First used (Dubai date) | Post | Where in the post | Note |
|---|---|---|---|---|
| gbp-094 | 9 Dec 2026 | Carousel "What Dubai parents say" (carousels/2026-12-09/parent-reviews/) | slide 1 cover (cover-photo.jpg, cropped) | one-on-one at the centre, back views |
| gbp-006 | 9 Dec 2026 | Carousel "What Dubai parents say" (carousels/2026-12-09/parent-reviews/) | slide 5 | tutor at the whiteboard |
| unsplash-riyas-mohammed-burj-khalifa | 9 Dec 2026 | Reel "Burj Khalifa 828 m" v2 (reels/2026-12-09/) | frame 0 | Photo: Riyas Mohammed / Unsplash |
| unsplash-alexey-demidov-head-on-book | 10 Dec 2026 | Carousel "I don't get it! Fractions, 7 pm" (carousels/2026-12-10/homework-7pm/) | slide 1 cover | Photo: Alexey Demidov / Unsplash |
| unsplash-sam-melchor-dubai-night-drive | 11 Dec 2026 | Carousel "Car quiz: 5 times tables" (carousels/2026-12-11/times-tables-60s/) | slide 1 cover (cropped + brightened) | Photo: Sam Melchor / Unsplash |
| gbp-025 | 11 Dec 2026 | Carousel "Car quiz: 5 times tables" (carousels/2026-12-11/times-tables-60s/) | slide 8 (bg-08-gbp-025.jpg) | founder at the whiteboard; replaced gbp-094 on 10 Dec because gbp-094 was already used on 9 Dec |
| unsplash-marissa-grootes-calendar | 12 Dec 2026 | Carousel "3 weeks off. 20 minutes a day." (carousels/2026-12-12/winter-plan-grade6/) | slide 1 cover (cropped to hide the printed year) | Photo: Marissa Grootes / Unsplash |
| gbp-012 | 12 Dec 2026 | Carousel "3 weeks off. 20 minutes a day." (carousels/2026-12-12/winter-plan-grade6/) | slide 8 (bg-08-gbp-012.jpg) | empty centre room, no people |
| unsplash-felirbe-airplane-window | 14 Dec 2026 | Carousel "Flying to India? The maths session comes too." (carousels/2026-12-13/india-online/, posted a day late) | slide 1 cover | Photo: @felirbe / Unsplash |
| gbp-021 | 14 Dec 2026 | Carousel "Flying to India? The maths session comes too." (carousels/2026-12-13/india-online/) | slide 4 (bg-04-gbp-021.jpg) | founder on a video call with a headset, no child |
| unsplash-chris-liverani-math-exam-pencil | 15 Dec 2026 | Carousel "Grade 7 test comes home: 62%." (carousels/2026-12-15/grade7-test-62/) | slide 1 cover | Photo: Chris Liverani / Unsplash |
| unsplash-kelly-sikkema-comp-book-pencils | 16 Dec 2026 | Carousel "Winter Maths Challenge #1" (carousels/2026-12-16/winter-challenge-1/) | slide 1 cover | Photo: Kelly Sikkema / Unsplash |
| unsplash-kevin-alloni-desk-lamp-night | 17 Dec 2026 | Carousel "Mock test: 30/100 in maths" (carousels/2026-12-17/jee-mock-30/) | slide 1 cover | Photo: Kevin Yudhistira Alloni / Unsplash |
| unsplash-haberdoedas-sale-tags-rack | 19 Dec 2026 | Carousel "Winter Maths Challenge #2" (carousels/2026-12-19/winter-challenge-2/) | slide 1 cover | Photo: Haberdoedas / Unsplash |
| unsplash-sam-phones-showroom | 21 Dec 2026 | Carousel "Winter Maths Challenge #3" (carousels/2026-12-21/winter-challenge-3/) | slide 1 cover | Photo: Sam / Unsplash |
| unsplash-damian-kamp-burj-khalifa-palms | 22 Dec 2026 | Carousel "When will I ever use this?" (carousels/2026-12-22/when-will-i-use-this/) | slide 1 cover | Photo: Damian Kamp / Unsplash |

Downloaded but not used yet: unsplash-eliza-cemme-reading-in-car.
Posts before 9 Dec (5–8 Dec carousels, older Reels) used no library photos. The 7 Dec Ridhima carousel used her own student-story slides (not from this library).
