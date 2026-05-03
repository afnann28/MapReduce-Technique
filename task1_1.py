{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "6d5f847d-8b5f-4f19-b9d9-8796db24e607",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "from pymongo import MongoClient"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "3b150292-d3ed-42e6-8cee-5ebb069ed4fe",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Loading data\n",
    "df = pd.read_csv('VideoGameSales.csv')"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "9b880b07-96a6-4eda-81a1-cef4d4f96cc8",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Filtering missing values\n",
    "# Ensure columns exist and drop rows with any missing values in required fields\n",
    "required_cols = ['Genre','Platform','Publisher','Global_Sales','Year']\n",
    "df_cleaned = df.dropna(subset=required_cols)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "7d18be2c-a62c-4aa2-885d-b828aa59e539",
   "metadata": {},
   "outputs": [],
   "source": [
    "# saving to task1_1_output.txt\n",
    "# ensuring tab seperation\n",
    "with open('task1_1_output.txt','w') as f:\n",
    "    for _, row in df_cleaned.iterrows():\n",
    "        line = f\"{row['Genre']}\\t{row['Platform']}\\t{row['Publisher']}\\t{row['Global_Sales']}\\t{row['Year']}\\n\"\n",
    "        f.write(line)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 18,
   "id": "7fe727b8-cce1-41bf-91d0-471ae39c9af6",
   "metadata": {},
   "outputs": [],
   "source": [
    "# insert into MongoDB\n",
    "client = MongoClient('mongodb://localhost:27017/')\n",
    "db = client['assignment1_db']\n",
    "collection = db['game_extracted']"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 19,
   "id": "5a08cc48-7b32-49c1-8fd4-a9f9c3ad5843",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Task 1.1 completed successfully.\n"
     ]
    }
   ],
   "source": [
    "# preparing documents for insertiion\n",
    "records = df_cleaned[required_cols].to_dict(orient='records')\n",
    "collection.insert_many(records)\n",
    "print(\"Task 1.1 completed successfully.\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0860fb58-db07-4e83-93d6-e2a5094bda18",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:mrjob_3111]",
   "language": "python",
   "name": "conda-env-mrjob_3111-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.11.15"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
