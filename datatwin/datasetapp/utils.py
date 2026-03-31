import pandas as pd
#from sdv.tabular import CTGAN   
from sdv.metadata import SingleTableMetadata
from sdv.single_table import CTGANSynthesizer
from sdmetrics.reports.single_table import QualityReport
import matplotlib.pyplot as plt
import os


MEDIA_OUTPUT ="media/outputs/"

def generate_synthetic(file_path, output_rows=1000):
    #load data
    real_data = pd.read_csv(file_path)

    #create metadata
    metadata = SingleTableMetadata()
    metadata.detect_from_dataframe(data=real_data)


    #initialize CTGAN with metadata
    model = CTGANSynthesizer(metadata)

    #train model
    model.fit(real_data)


    #generating synthetic data
    synthetic_data = model.sample(output_rows)

    #save synthetic data
    synthetic_file = os.path.join(MEDIA_OUTPUT,"synthetic_data.csv")
    synthetic_data.to_csv(synthetic_file, index=False)

    #get privacy scorecard
    report = QualityReport()
    report.generate(real_data,synthetic_data, metadata.to_dict())
    score = report.get_score()


    #save simple charts along with file
    for col in real_data.select_dtypes(include=['int64','float64']).columns:
        plt.switch_backend('Agg')
        plt.figure()
        plt.hist(real_data[col],alpha=0.5 , label='Real')
        plt.hist(synthetic_data[col],alpha=0.5, label='Synthetic')
        plt.legend()
        plt.savefig(os.path.join(MEDIA_OUTPUT,f"{col}_hist.png"))
        plt.close()
    
    return synthetic_file, score
