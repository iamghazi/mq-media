# Photo library for carousels

- `mq/`: real Math Quotient photos (centre, tutor desk, worksheets, online session screen). Use first.
  Children's faces only with written parent consent; note it in the file name, e.g. `consent-ananya-desk.jpg`.
- `stock/`: free stock photos (Unsplash, Pexels) of everyday scenes: kitchen-table homework, school bag, Dubai places.
  Name files `<source>-<photographer>-<what>.jpg`, e.g. `unsplash-jane-doe-homework-table.jpg`.
  Never present a stock child as an MQ student. Add `"credit": "Photo: Jane Doe / Unsplash"` on the slide.

Getting photos in: list them in `urls.txt` in the folder (see toolkit README, fetch-images), or upload: GitHub web page > this folder > Add file > Upload files. Any size; the carousel tool crops to 1080 x 1350.
In slides.json: `{"type":"photo","img":"../../../photos/stock/<file>.jpg","title":"...","sub":"...","credit":"..."}`
(`img` is relative to the slides.json file), or add `"img"` to a cover slide.
