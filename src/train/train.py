
import os
import  sys
import joblib
sys.path.append(os.path.join(os.path.dirname(__file__), "../src"))

import pandas as pd
import structlog

logger = structlog.getLogger()

from utils.utils import load_config_file, save_model

class TrainModel:
    def __init__(self, dados_x: pd.DataFrame, dados_y: pd.DataFrame):
        self.dados_x = dados_x
        self.dados_y = dados_y
        self.model_name = load_config_file().get('model_name')

    def train_model(self, model):
        model.fit(self.dados_x, self.dados_y)
        save_model(modelo=model, filename=self.model_name)

        return model