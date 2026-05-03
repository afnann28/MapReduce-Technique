# MapReduce Video Game Sales Analysis

## Overview

This project implements MapReduce-based data processing using Python (mrjob) and MongoDB to analyze video game sales data.

## Dataset

VideoGameSales.csv containing:

* Name
* Platform
* Year
* Genre
* Publisher
* Global_Sales

## Technologies Used

* Python
* MongoDB
* pymongo
* mrjob

## Task Breakdown

### Task 1

* Extract valid records into tuples:
  <genre, platform, publisher, globalSales, year>
* Store results in:

  * task1_1_output.txt
  * MongoDB collection: game_extracted
* Compute total global sales per genre using MapReduce

### Task 2

#### Task 2.1

* Top 3 platforms by total sales
* Yearly sales trend (line plot)

#### Task 2.2

* Top 3 genres
* Sales aggregated by decade

#### Task 2.3

* Top publishers within top platforms
* Decade-based sales trends

## Outputs

All outputs are stored in the `/outputs` directory.

## Report

See `/report/report.pdf` for full explanation including:

* Flowcharts
* Pseudocode
* Methodology

## Notes

* All MapReduce logic implemented using mrjob
* Tab-delimited output format used as required
