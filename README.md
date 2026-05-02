# Sales Data Analyser

A Dockerised Python data analysis project that cleans and analyses messy sales data.

## What it does
- Loads a CSV with missing values
- Cleans data (drops missing regions, fills missing revenue with 0)
- Outputs key stats: total revenue, regional breakdown, category averages
- Detects outliers using standard deviation

## How to run
```bash
docker build -t sales-analyser .
docker run sales-analyser
```

## Key findings
- North region contributed 70.82% of total revenue
- Electronics outperformed Clothing in both volume and average revenue
- One outlier detected: $3,100 sale on 2024-01-20 (North)

## Tools used
- Python 3.11
- pandas, numpy
- Docker
