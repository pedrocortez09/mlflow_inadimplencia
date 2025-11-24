import os
import  sys

sys.path.append(os.path.join(os.path.dirname(__file__), "../src"))

import pandas as pd
from sklearn.pipeline import Pipeline
import structlog

logger = structlog.getLogger()

class DataPrePreprocess:
    def __init__(self, pipe: Pipeline):
        self.pipe = pipe
        self.trained_pipe = None
    
    def train(self, dataframe: pd.DataFrame):
        logger.info('Preprocessameto iniciou..')
        self.trained_pipe = self.pipe.fit(dataframe)

    def trasform(self, dataframe: pd.DataFrame):
        if self.trained_pipe is None:
            raise ValueError("Pipeline não foi treinado")
        logger.info('Transformação dos dados iniciou..')
        data_processed = self.trained_pipe.transform(dataframe)
        return data_processed