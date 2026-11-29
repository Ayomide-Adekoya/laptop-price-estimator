# laptop-price-estimator

Used laptop price estimator built with Python, scikit-learn and Streamlit.

Pick a laptop's specs (brand, processor, graphics, RAM, storage, screen size,
condition, touchscreen) and the app returns an estimated price with a likely
range of about ±17%.

## Project files

| File | What it is |
| --- | --- |
| `app.py` | The Streamlit web app |
| `rf_model.pkl` | Trained random forest model |
| `columns.json` | Feature columns the model expects |
| `choices.json` | Options shown in the dropdowns |
| `machine_learning.ipynb` | Notebook used to clean the data and train the model |
| `requirements.txt` | Python packages needed to run the app |

## Run it locally

1. Install Python 3.10–3.12 (scikit-learn 1.6.1 may not install on newer versions).
2. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the app:

   ```bash
   python -m streamlit run app.py
   ```

4. Open http://localhost:8501 in your browser.

## Note on versions

`rf_model.pkl` was saved with scikit-learn 1.6.1, so `requirements.txt` pins
that version. Loading the model with a different version shows an
`InconsistentVersionWarning` and can give slightly different predictions.
