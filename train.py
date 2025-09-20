# %%

import pandas as pd

df = pd.read_csv("dataset.csv")
df.head()
# %%
features = {
    "1.a_idade": "idade",  
    "1.b_genero": "genero",  
    "1.d_pcd": "pcd",  
    "1.i.1_uf_onde_mora": "uf_onde_mora",  
    "2.f_cargo_atual": "cargo_atual",  
    "2.g_nivel": "nivel",  
    "2.i_tempo_de_experiencia_em_dados": "tempo_de_experiencia_em_dados",  
    "2.j_tempo_de_experiencia_em_ti": "tempoDeExperienciaEmTI",  
    "2.l.4_Flexibilidade de trabalho remoto":"flexibilidadeTrabalhoRemoto",
}

target = "2.h_faixa_salarial"

columns = list(features.keys()) + [target]

