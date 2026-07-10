#!/bin/bash
set -e
echo "❤️ Heart Disease Risk Analytics – Health Data Project"
echo "Installing requirements..."
pip install -r requirements.txt -q
echo "Running EDA + Modeling..."
python src/analysis.py
echo "Building executive HTML dashboard..."
python src/build_report.py
echo ""
echo "✅ Done!"
echo "Open: reports/report.html"
echo "Figures: reports/figures/"
