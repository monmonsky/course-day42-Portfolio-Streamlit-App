import streamlit as st
import pandas as pd
import pickle
import os
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

st.header("Data dan Model Visualization")

st.markdown("""
Halaman ini menampilkan visualisasi dari dataset dan performa model machine learning
yang digunakan untuk prediksi harga rumah.
""")

# Load data dan metrics
data_path = "data/sample_data.csv"
metrics_path = "models/model_metrics.pkl"

if os.path.exists(data_path) and os.path.exists(metrics_path):

    df = pd.read_csv(data_path)

    with open(metrics_path, 'rb') as f:
        metrics = pickle.load(f)

    # Pilihan visualisasi
    st.subheader("Pilih Tipe Visualisasi")
    viz_option = st.selectbox(
        "Pilih visualisasi yang ingin ditampilkan:",
        ["Data Distribution", "Feature Correlation", "Model Performance", "Feature Importance"]
    )

    st.divider()

    if viz_option == "Data Distribution":
        st.subheader("Distribusi Data")

        # Pilih kolom untuk visualisasi
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        selected_col = st.selectbox("Pilih kolom untuk melihat distribusi:", numeric_cols)

        fig, ax = plt.subplots(figsize=(10, 6))
        ax.hist(df[selected_col], bins=30, edgecolor='black', alpha=0.7)
        ax.set_xlabel(selected_col)
        ax.set_ylabel('Frequency')
        ax.set_title(f'Distribution of {selected_col}')
        ax.grid(True, alpha=0.3)
        st.pyplot(fig)

        # Statistik deskriptif
        st.write("Statistik Deskriptif:")
        st.write(df[selected_col].describe())

    elif viz_option == "Feature Correlation":
        st.subheader("Korelasi Antar Fitur")

        # Heatmap korelasi
        fig, ax = plt.subplots(figsize=(12, 8))
        correlation_matrix = df.corr()
        sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm',
                   center=0, ax=ax, square=True, linewidths=1)
        ax.set_title('Feature Correlation Matrix')
        st.pyplot(fig)

        # Top correlations dengan target
        st.write("Korelasi dengan SalePrice:")
        correlations = df.corr()['SalePrice'].sort_values(ascending=False)
        st.dataframe(correlations)

    elif viz_option == "Model Performance":
        st.subheader("Performa Model")

        # Metrics summary
        col1, col2 = st.columns(2)

        with col1:
            st.metric("Train RMSE", f"${metrics['train_rmse']:,.2f}")
            st.metric("Train R² Score", f"{metrics['train_r2']:.4f}")
            st.metric("Train MAE", f"${metrics['train_mae']:,.2f}")

        with col2:
            st.metric("Test RMSE", f"${metrics['test_rmse']:,.2f}")
            st.metric("Test R² Score", f"{metrics['test_r2']:.4f}")
            st.metric("Test MAE", f"${metrics['test_mae']:,.2f}")

        st.divider()

        # Bar chart perbandingan train vs test
        st.write("Perbandingan Metrik Train vs Test:")

        metrics_comparison = pd.DataFrame({
            'Metric': ['RMSE', 'R² Score', 'MAE'],
            'Train': [metrics['train_rmse'], metrics['train_r2'], metrics['train_mae']],
            'Test': [metrics['test_rmse'], metrics['test_r2'], metrics['test_mae']]
        })

        # Normalize untuk visualisasi yang lebih baik
        fig, axes = plt.subplots(1, 3, figsize=(15, 5))

        # RMSE
        axes[0].bar(['Train', 'Test'], [metrics['train_rmse'], metrics['test_rmse']], color=['blue', 'orange'])
        axes[0].set_title('RMSE Comparison')
        axes[0].set_ylabel('RMSE Value')
        axes[0].grid(True, alpha=0.3)

        # R2 Score
        axes[1].bar(['Train', 'Test'], [metrics['train_r2'], metrics['test_r2']], color=['blue', 'orange'])
        axes[1].set_title('R² Score Comparison')
        axes[1].set_ylabel('R² Score')
        axes[1].set_ylim([0, 1])
        axes[1].grid(True, alpha=0.3)

        # MAE
        axes[2].bar(['Train', 'Test'], [metrics['train_mae'], metrics['test_mae']], color=['blue', 'orange'])
        axes[2].set_title('MAE Comparison')
        axes[2].set_ylabel('MAE Value')
        axes[2].grid(True, alpha=0.3)

        plt.tight_layout()
        st.pyplot(fig)

        st.info("""
        **Interpretasi:**
        - RMSE (Root Mean Squared Error): Semakin rendah semakin baik
        - R² Score: Mendekati 1 berarti model sangat baik (0-1)
        - MAE (Mean Absolute Error): Semakin rendah semakin baik
        """)

    elif viz_option == "Feature Importance":
        st.subheader("Feature Importance")

        # Get feature importance
        feature_importance = metrics['feature_importance']
        features = list(feature_importance.keys())
        importance = list(feature_importance.values())

        # Sort by importance
        sorted_idx = np.argsort(importance)[::-1]
        sorted_features = [features[i] for i in sorted_idx]
        sorted_importance = [importance[i] for i in sorted_idx]

        # Bar plot
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(sorted_features, sorted_importance, color='steelblue')
        ax.set_xlabel('Importance')
        ax.set_title('Feature Importance dalam Model')
        ax.grid(True, alpha=0.3, axis='x')
        st.pyplot(fig)

        # Tabel importance
        importance_df = pd.DataFrame({
            'Feature': sorted_features,
            'Importance': sorted_importance
        })
        importance_df['Importance %'] = (importance_df['Importance'] * 100).round(2)

        st.write("Tabel Feature Importance:")
        st.dataframe(importance_df)

        st.info("""
        **Interpretasi:**
        Feature importance menunjukkan seberapa penting setiap fitur dalam membuat prediksi.
        Nilai lebih tinggi berarti fitur tersebut lebih berpengaruh terhadap hasil prediksi.
        """)

else:
    st.warning("Data atau metrics tidak ditemukan. Jalankan train_model.py terlebih dahulu.")

    if st.button("Train Model Sekarang"):
        st.info("Silakan jalankan script: python models/train_model.py")
