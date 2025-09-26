# preprocessing.py (FINAL CORRECTED VERSION)

import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline # Ensure Pipeline is imported

def get_column_types(df):
    """Identifies column types as numeric or categorical."""
    numeric_features = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_features = df.select_dtypes(include=['object', 'category']).columns.tolist()
    return numeric_features, categorical_features

def get_preprocessor(df):
    """
    Creates a full preprocessing pipeline that handles missing values,
    scales numeric data, and encodes categorical data.
    """
    numeric_features, categorical_features = get_column_types(df)

    # Create a pipeline for NUMERIC features:
    # Step 1: Impute (fill) missing values with the median
    # Step 2: Scale the data
    numeric_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ])

    # Create a pipeline for CATEGORICAL features:
    # Step 1: Impute (fill) missing values with the most frequent category
    # Step 2: One-Hot Encode the categories
    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('onehot', OneHotEncoder(handle_unknown='ignore'))
    ])

    # Combine both pipelines into a single preprocessor
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, numeric_features),
            ('cat', categorical_transformer, categorical_features)
        ],
        remainder='passthrough'
    )
    
    return preprocessor