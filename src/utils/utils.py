import os
import yaml
import joblib

def load_config_file():
    diretorio_atual = os.path.dirname(os.path.abspath(__file__))

    caminho_relativo = os.path.join('..', '..', 'config', 'config.yaml')

    config_file_path = os.path.abspath(os.path.join(diretorio_atual, caminho_relativo))
    
    config_file = yaml.safe_load(open(config_file_path, 'rb'))

    return config_file

def save_model(modelo, filename):
    diretorio_atual = os.path.dirname(os.path.abspath(__file__))
    caminho_relativo = os.path.join('..', '..', 'models')
    model_dir = os.path.abspath(os.path.join(diretorio_atual, caminho_relativo))

    os.makedirs(model_dir, exist_ok=True)

    caminho_completo = os.path.join(model_dir, filename)

    joblib.dump(modelo, caminho_completo)
    return caminho_completo