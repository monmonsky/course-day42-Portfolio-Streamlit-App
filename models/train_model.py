import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import pickle
import os

def create_sample_data():
    """
    Membuat sample data untuk house price prediction
    """
    np.random.seed(42)
    n_samples = 1000

    data = {
        'OverallQual': np.random.randint(1, 11, n_samples),
        'GrLivArea': np.random.randint(800, 4000, n_samples),
        'GarageCars': np.random.randint(0, 4, n_samples),
        'TotalBsmtSF': np.random.randint(0, 2000, n_samples),
        'FullBath': np.random.randint(1, 4, n_samples),
        'YearBuilt': np.random.randint(1950, 2022, n_samples),
        'TotRmsAbvGrd': np.random.randint(3, 12, n_samples),
    }

    df = pd.DataFrame(data)

    # Generate target variable dengan formula yang realistic
    df['SalePrice'] = (
        df['OverallQual'] * 15000 +
        df['GrLivArea'] * 80 +
        df['GarageCars'] * 10000 +
        df['TotalBsmtSF'] * 30 +
        df['FullBath'] * 8000 +
        (df['YearBuilt'] - 1950) * 500 +
        df['TotRmsAbvGrd'] * 5000 +
        np.random.normal(0, 20000, n_samples)
    )

    return df

def train_and_save_model():
    """
    Train model dan save ke file
    """
    print("Generating sample data...")
    df = create_sample_data()

    # Split features dan target
    X = df.drop('SalePrice', axis=1)
    y = df['SalePrice']

    # Split train dan test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    print("Training model...")
    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=15,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42
    )

    model.fit(X_train, y_train)

    # Evaluasi model
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)

    train_rmse = np.sqrt(mean_squared_error(y_train, y_pred_train))
    test_rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))
    train_r2 = r2_score(y_train, y_pred_train)
    test_r2 = r2_score(y_test, y_pred_test)

    print(f"\nModel Performance:")
    print(f"Train RMSE: {train_rmse:.2f}")
    print(f"Test RMSE: {test_rmse:.2f}")
    print(f"Train R2: {train_r2:.4f}")
    print(f"Test R2: {test_r2:.4f}")

    # Save model
    model_path = os.path.join(os.path.dirname(__file__), 'house_price_model.pkl')
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)

    print(f"\nModel saved to: {model_path}")

    # Save sample test data
    sample_data_path = os.path.join(os.path.dirname(__file__), '../data/sample_data.csv')
    df.to_csv(sample_data_path, index=False)
    print(f"Sample data saved to: {sample_data_path}")

    # Save metrics
    metrics = {
        'train_rmse': train_rmse,
        'test_rmse': test_rmse,
        'train_r2': train_r2,
        'test_r2': test_r2,
        'train_mae': mean_absolute_error(y_train, y_pred_train),
        'test_mae': mean_absolute_error(y_test, y_pred_test),
        'feature_importance': dict(zip(X.columns, model.feature_importances_))
    }

    metrics_path = os.path.join(os.path.dirname(__file__), 'model_metrics.pkl')
    with open(metrics_path, 'wb') as f:
        pickle.dump(metrics, f)

    print(f"Metrics saved to: {metrics_path}")

    return model, metrics

if __name__ == "__main__":
    train_and_save_model()
