# Sydney Airbnb Price Analysis

What drives Airbnb prices in Sydney, and how well can a simple model predict them?

Data: Inside Airbnb, Sydney listings compiled 16 September 2026 (https://insideairbnb.com/get-the-data/). The data is not included here; download listings.csv.gz and put it in a data/ folder to re-run the notebook.

## Cleaning
- 20,833 listings; 17,721 have a price. Listings without a price were dropped.
- Prices were stored as text (for example "$120.00") and converted to numbers.
- Listings under $30 or over $2,000 per night were removed (458 rows, about 2.6%) as likely errors or rare luxury properties. The findings describe typical listings.
- 17,263 listings remain.

## Findings
- Prices are right-skewed: the median is far below the mean.
- Room type matters most. Median price per night: entire home/apt $385, private room $125, shared room $66. Entire homes are 78% of listings.
- Pittwater looked the most expensive area (median $604), but for entire homes sleeping 2 guests its median is only $291. Most of its high price came from larger houses.
- Even for the same size of home, Manly stays the most expensive of the areas with enough listings (median $342.50, about 19% above the city council).

![Median price by area](images/price_by_area.png)

## Model
Predicting nightly price from room type, area, guests, bedrooms and number of reviews, tested on 20% of listings the model had not seen.

- Baseline (same median price for everyone): average error $202
- Linear regression: $136
- Random forest: $132

The models are about a third better than the baseline but still far from precise: a typical listing is off by about $130. Feature importance shows bedrooms, number of reviews, room type and guests matter most.

![Top features](images/feature_importance.png)

## Limitations
- Many price drivers are missing (exact location, bathrooms, amenities, quality).
- Feature importance shows what the model used, not what causes prices.
- Prices are asking prices on one date, not what guests actually paid.

## Next steps
Add latitude/longitude, bathrooms, review scores and amenities, and compare the error.

## Run it
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    jupyter notebook
