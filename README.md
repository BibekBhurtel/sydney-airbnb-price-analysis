# Sydney Airbnb Price Analysis

**Live demo:** https://sydney-airbnb-price-analysis-5ple8i7fj8jtarwudgnjwu.streamlit.app/

**Live demo:** https://sydney-airbnb-price-analysis-5ple8i7fj8jtarwudgnjwu.streamlit.app/

**Live demo:** PASTE-YOUR-APP-LINK-HERE

What drives Airbnb prices in Sydney, and how well can a model predict them?

Data: Inside Airbnb, Sydney listings compiled 16 September 2026 (https://insideairbnb.com/get-the-data/). The data is not included here; download listings.csv.gz and put it in a data/ folder to re-run the notebook.

## Cleaning
- 20,833 listings; 17,721 have a price. Listings without a price were dropped.
- Prices were stored as text (for example "$120.00") and converted to numbers.
- Listings under $30 or over $2,000 per night were removed (458 rows, about 2.6%) as likely errors or rare luxury properties. The findings describe typical listings.
- 17,263 listings remain. Bathroom counts were taken from text such as "1.5 baths" and capped at 6; amenities were counted; missing review ratings were filled with the median and flagged.

![Price distribution](images/price_histogram.png)

## Findings
- Prices are right-skewed: the median is far below the mean.
- Room type matters most. Median price per night: entire home/apt $385, private room $125, shared room $66. Entire homes are 78% of listings.
- Pittwater looked the most expensive area (median $604), but for entire homes sleeping 2 guests its median is only $291. Most of its high price came from larger houses.
- Even for the same size of home, Manly stays the most expensive of the areas with enough listings (median $342.50, about 19% above the city council).

![Median price by area](images/price_by_area.png)

## Models
Predicting nightly price, tested on 20% of listings the models had not seen. Error is the average number of dollars the prediction is off by.

| Model | Original features | With location, bathrooms, amenities and ratings |
|---|---|---|
| Baseline (same median price for everyone) | $201 | $201 |
| Linear regression | $134 | $130 |
| Random forest | $132 | $111 |

Original features: room type, area, guests, bedrooms, number of reviews. Added: latitude, longitude, bathrooms, shared bathroom, number of amenities, review rating.

The random forest improved by 16% and is about 45% better than the baseline. Linear regression barely improved, probably because price does not change in a straight line with location. A typical listing is still off by about $110, so this is not a precise price predictor.

Top features of the improved forest: bedrooms (0.36), longitude (0.19), latitude (0.09), private room (0.07), number of amenities (0.07) and bathrooms (0.06). The importance of number of reviews fell from 0.19 to 0.04 once better information was available, suggesting it was a stand-in for other things.

![Top features](images/feature_importance_new.png)

## Limitations
- Many price drivers are still missing (views, photos, quality, exact property type).
- Feature importance shows what the model used, not what causes prices.
- Prices are asking prices on one date, not what guests actually paid.
- Results come from a single train/test split.

## Next steps
Cross-validation, predicting the log of the price, and tuning the random forest.

## Run it
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    jupyter notebook

## Try the app
A small Streamlit app estimates a nightly price from a listing's details.

    pip install -r requirements.txt
    streamlit run app.py

The app uses a slightly simpler random forest (average error about $110 on held-out listings). The location is the middle of the chosen area, not an exact address, so treat the estimate as a rough guide.
