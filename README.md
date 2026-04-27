# CCE Center – Thailand GHG Emissions Map

Interactive Streamlit prototype for a CCE Center map dashboard using illustrative mock GHG emission data in Thailand.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Cloud

1. Create a GitHub repository.
2. Upload `app.py` and `requirements.txt`.
3. Go to Streamlit Cloud.
4. Select your repository.
5. Set main file path to `app.py`.
6. Deploy.

## Notes

- This prototype uses mock province centroid data and bubble-map visualization.
- For production, replace the mock centroid layer with official Thailand province polygons using GeoJSON, OGC services, or an enterprise GIS API.
- All GHG numbers are illustrative only.
