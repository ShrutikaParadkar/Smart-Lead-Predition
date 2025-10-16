#!/usr/bin/env python
# coding: utf-8

# ## Create SQLAlchemy Setup to handle SQL tasks

# In[1]:


# db_utils.py

from sqlalchemy import create_engine, Table, Column, Integer, String, Float, Boolean, MetaData, DateTime
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import pandas as pd

# Initialize engine
engine = create_engine('sqlite:///leads.db')
Session = sessionmaker(bind=engine)
session = Session()
metadata = MetaData()

# Define a predictions log table
prediction_log = Table(
    'prediction_log', metadata,
    Column('id', Integer, primary_key=True),
    Column('name', String),
    Column('engagement_score', Float),
    Column('predicted_conversion', Boolean),
    Column('model_confidence', Float),
    Column('timestamp', DateTime, default=datetime.utcnow)
)

# Create the table if it doesn't exist
metadata.create_all(engine)


# ## Step 2.2: Query Leads Dynamically

# In[2]:


# Get leads from a specific industry and traffic source
def get_filtered_leads(industry=None, source=None):
    query = "SELECT * FROM leads WHERE 1=1"
    if industry:
        query += f" AND industry = '{industry}'"
    if source:
        query += f" AND traffic_source = '{source}'"
    
    return pd.read_sql(query, engine)


# ## Step 2.3: Insert Prediction and Log It

# In[3]:


def log_prediction(name, engagement_score, prediction, confidence):
    insert_query = prediction_log.insert().values(
        name=name,
        engagement_score=engagement_score,
        predicted_conversion=bool(prediction),
        model_confidence=confidence,
        timestamp=datetime.utcnow()
    )
    with engine.connect() as conn:
        conn.execute(insert_query)


# ## Sample Usage

# In[6]:


import sys
sys.path.append('.')

from db_utils import log_prediction


# In[ ]:




