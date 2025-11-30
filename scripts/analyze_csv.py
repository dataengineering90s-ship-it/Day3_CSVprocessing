# -*- coding: utf-8 -*-
"""
Created on Sun Nov 30 08:25:46 2025

@author: sirin
"""

import pandas as pd

df = pd.read_csv("../data/sales.csv")

print("===== HEAD =====")
print(df.head())

print("\n===== SCHEMA (dtypes) =====")
print(df.dtypes)

print("\n===== SHAPE =====")
print(df.shape)

print("\n===== INFO =====")
print(df.info())
