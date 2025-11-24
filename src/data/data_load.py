import os
import  sys

sys.path.append(os.path.join(os.path.dirname(__file__), "../src"))

import pandas as pd
import structlog

logger = structlog.getLogger()

from utils.utils import load_config_file

class DataLoad:
    '''Classe Data load'''

    def __init__(self) -> None:
        pass

    def load_data(self, dataset_name: str) -> pd.DataFrame:
        '''Carrega os dados a partir o nome do dataset fornecido
        
        Args:
            dataset_name (str), o nome do dataset a ser carregado

        return:

        raises:
        '''
        logger.info(f'Começando a carga com o {dataset_name}')
        dataset = load_config_file().get(dataset_name)

        try:
            dataset = load_config_file().get(dataset_name)
            if dataset is None:
                raise ValueError(f"Erro: O nome do dataset está incorreto: {dataset}")
            loaded_data = pd.read_csv(f"../data/raw/{dataset}", index_col=0)
            return loaded_data
        except ValueError as ve:
            logger.error(str(ve))
        except Exception as e:
            logger.error(f"Erro inesperado: {str(e)}")
            