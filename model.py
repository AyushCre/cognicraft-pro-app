# model.py

from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.cluster import KMeans
from sklearn.pipeline import Pipeline

def build_regression_pipeline(preprocessor):
    """Builds a pipeline with a preprocessor and a Linear Regression model."""
    pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('regressor', LinearRegression())
    ])
    return pipeline

def build_classification_pipeline(preprocessor):
    """Builds a pipeline with a preprocessor and a Logistic Regression model."""
    pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('classifier', LogisticRegression(max_iter=1000))
    ])
    return pipeline

def build_clustering_pipeline(preprocessor):
    """Builds a pipeline for KMeans clustering."""
    pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('clusterer', KMeans(n_clusters=3, random_state=42, n_init=10))
    ])
    return pipeline