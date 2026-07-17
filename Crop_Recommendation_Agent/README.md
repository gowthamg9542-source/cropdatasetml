# AI Crop Recommendation Agent

A professional Streamlit-based farming assistant that recommends the best crop based on soil and weather parameters, provides cultivation guidance, stores cultivation records, and displays weather and analytics dashboards.

## Features

- Crop recommendation using a trained RandomForest model
- Confidence score for recommended crop
- Cultivation guidance for each predicted crop
- Record management with add/view/download support
- Weather fetch using OpenWeatherMap or simulated values
- Analytics dashboard with Plotly charts

## Project Structure

Crop_Recommendation_Agent/
- app.py
- recommendation.py
- cultivation.py
- weather.py
- utils.py
- crop_model.pkl
- scaler.pkl
- label_encoder.pkl
- cultivation_records.csv
- requirements.txt
- README.md

## Setup Instructions

1. Open the project in VS Code.
2. Create a Python virtual environment:

```bash
python -m venv venv
```

3. Activate the environment:

- Windows PowerShell:
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- Windows Command Prompt:
  ```cmd
  .\venv\Scripts\activate.bat
  ```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Streamlit App

From the `Crop_Recommendation_Agent` folder, run:

```bash
streamlit run app.py
```

## Notes

- `crop_model.pkl` must be placed in the project folder.
- If you have an OpenWeatherMap API key, set it as the environment variable `OPENWEATHER_API_KEY` for live weather.
- The application will create `cultivation_records.csv` automatically.
