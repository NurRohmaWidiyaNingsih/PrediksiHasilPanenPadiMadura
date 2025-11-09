import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from sklearn.metrics import mean_absolute_percentage_error, mean_squared_error

def run_des(train, test, alpha=0.2, beta=None):
    """
    Jalankan model Double Exponential Smoothing (DES)
    dengan parameter manual seperti di kode Colab.
    Memproses per kabupaten dan kecamatan, lalu agregasi hasilnya.
    """

    if beta is None:
        beta = 1 - alpha

    # Deteksi nama kolom (case-insensitive)
    tahun_col = 'Tahun' if 'Tahun' in train.columns else 'tahun'
    produksi_col = 'Produksi' if 'Produksi' in train.columns else 'produksi'
    kabupaten_col = 'Kabupaten' if 'Kabupaten' in train.columns else 'kabupaten'
    kecamatan_col = 'Kecamatan' if 'Kecamatan' in train.columns else 'kecamatan'

    # Pastikan kolom yang diperlukan ada
    assert tahun_col in train.columns, f"Kolom '{tahun_col}' tidak ditemukan"
    assert produksi_col in train.columns, f"Kolom '{produksi_col}' tidak ditemukan"
    assert kabupaten_col in train.columns, f"Kolom '{kabupaten_col}' tidak ditemukan"
    assert kecamatan_col in train.columns, f"Kolom '{kecamatan_col}' tidak ditemukan"

    # Pastikan kolom Tahun adalah numerik
    train[tahun_col] = pd.to_numeric(train[tahun_col], errors='coerce')
    test[tahun_col] = pd.to_numeric(test[tahun_col], errors='coerce')

    results = []
    all_y_test = []
    all_y_pred = []
    predictions_detail = []  # Untuk menyimpan detail prediksi per tahun
    
    # Loop per kabupaten dan kecamatan (seperti di Colab)
    for kab in train[kabupaten_col].unique():
        # Ambil data per kabupaten
        train_kab = train[train[kabupaten_col] == kab]
        test_kab = test[test[kabupaten_col] == kab]

        # Loop untuk setiap kecamatan dalam kabupaten
        for kec in train_kab[kecamatan_col].unique():
            # Filter data untuk kecamatan ini
            train_kec = train_kab[train_kab[kecamatan_col] == kec]
            test_kec = test_kab[test_kab[kecamatan_col] == kec]

            # Agregasi per tahun untuk kecamatan ini (jika ada duplikat)
            train_kec = train_kec.groupby([tahun_col])[produksi_col].mean().reset_index()
            test_kec = test_kec.groupby([tahun_col])[produksi_col].mean().reset_index()

            # Pastikan data terurut berdasarkan tahun
            train_kec = train_kec.sort_values(tahun_col)
            test_kec = test_kec.sort_values(tahun_col)

            # Skip jika tidak ada data testing atau training kurang dari 2 titik
            if len(test_kec) == 0 or len(train_kec) < 2:
                continue

            # Siapkan data time series
            y_train = pd.Series(train_kec[produksi_col].values, index=train_kec[tahun_col])
            y_test = pd.Series(test_kec[produksi_col].values, index=test_kec[tahun_col])

            try:
                # Fit model DES dengan parameter manual
                model = ExponentialSmoothing(
                    y_train,
                    trend='add',
                    seasonal=None,
                    initialization_method='estimated'
                ).fit(smoothing_level=alpha, smoothing_trend=beta, optimized=False)

                # Prediksi untuk periode testing
                forecast_horizon = len(y_test)
                y_pred = model.forecast(steps=forecast_horizon)
                y_pred.index = y_test.index

                # Hitung metrik per kecamatan
                mape_kec = mean_absolute_percentage_error(y_test, y_pred) * 100
                rmse_kec = np.sqrt(mean_squared_error(y_test, y_pred))

                results.append({
                    'Kabupaten': kab,
                    'Kecamatan': kec,
                    'Tahun_Training': f"{int(train_kec[tahun_col].min())}-{int(train_kec[tahun_col].max())}",
                    'Tahun_Testing': f"{int(test_kec[tahun_col].min())}-{int(test_kec[tahun_col].max())}",
                    'Jumlah_Train': len(train_kec),
                    'Jumlah_Test': len(test_kec),
                    'MAPE': mape_kec,
                    'RMSE': rmse_kec
                })

                # Simpan detail prediksi per tahun
                for i, (idx, pred_val) in enumerate(y_pred.items()):
                    predictions_detail.append({
                        'Kabupaten': kab,
                        'Kecamatan': kec,
                        'Tahun': int(idx),
                        'Produksi_Aktual': y_test.iloc[i],
                        'Produksi_Prediksi': pred_val,
                        'Error_Absolut': abs(y_test.iloc[i] - pred_val),
                        'Error_Persen': abs((y_test.iloc[i] - pred_val) / y_test.iloc[i]) * 100
                    })

                # Kumpulkan semua prediksi untuk evaluasi keseluruhan
                all_y_test.extend(y_test.values)
                all_y_pred.extend(y_pred.values)

            except Exception as e:
                print(f"Error untuk {kab}, {kec}: {str(e)}")
                continue

    # Hitung MAPE dan RMSE keseluruhan
    # Menggunakan rata-rata MAPE per kecamatan (seperti di Colab)
    if results:
        results_df_temp = pd.DataFrame(results)
        mape_overall = results_df_temp['MAPE'].mean()  # Rata-rata MAPE per kecamatan
        rmse_overall = results_df_temp['RMSE'].mean()  # Rata-rata RMSE per kecamatan
    else:
        mape_overall = 0
        rmse_overall = 0

    # Buat visualisasi ringkasan
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Plot 1: MAPE per kecamatan
    if results:
        results_df = pd.DataFrame(results)
        top_10 = results_df.nsmallest(10, 'MAPE')
        
        ax1.barh(range(len(top_10)), top_10['MAPE'].values)
        ax1.set_yticks(range(len(top_10)))
        ax1.set_yticklabels([f"{row['Kabupaten'][:10]}...\n{row['Kecamatan'][:10]}..." 
                             for _, row in top_10.iterrows()], fontsize=8)
        ax1.set_xlabel('MAPE (%)')
        ax1.set_title('Top 10 Kecamatan dengan MAPE Terendah')
        ax1.grid(True, alpha=0.3, axis='x')
        
        # Plot 2: Scatter plot aktual vs prediksi
        ax2.scatter(all_y_test, all_y_pred, alpha=0.5)
        ax2.plot([min(all_y_test), max(all_y_test)], 
                 [min(all_y_test), max(all_y_test)], 
                 'r--', label='Perfect Prediction')
        ax2.set_xlabel('Produksi Aktual')
        ax2.set_ylabel('Produksi Prediksi')
        ax2.set_title(f'Aktual vs Prediksi\nMAPE: {mape_overall:.2f}%')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
    
    fig.tight_layout()

    # Kembalikan prediksi dalam format yang sesuai dengan test data
    y_pred_return = pd.Series(all_y_pred, index=range(len(all_y_pred)))

    return {
        "mape": mape_overall,
        "rmse": rmse_overall,
        "y_pred": y_pred_return,
        "fig": fig,
        "summary": results,  # Ringkasan per kecamatan
        "details": predictions_detail  # Detail prediksi per tahun
    }
