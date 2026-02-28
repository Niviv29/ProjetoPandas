import numpy as np
import pandas as pd

class Motor:
    def __init__(self, caminho_do_arquivo):
        # Preparar para as análises
        self.df = pd.read_csv(caminho_do_arquivo)
        self.df['Data'] = pd.to_datetime(self.df['Data'])
        self.df.set_index('Data', inplace=True)

    def aplicacao(self, tempo_curto=9, tempo_longo=21):
        # Cálculo das médias móveis
        self.df['Media_Curta'] = self.df['Fechamento'].rolling(window=tempo_curto).mean()
        self.df['Media_Longa'] = self.df['Fechamento'].rolling(window=tempo_longo).mean()

        self.df['Sinal'] = np.where(self.df['Media_Curta'] > self.df['Media_Longa'], 1, 0)

    def calculo_retorno(self):
        #Cálculo da estratégia da aplicação
        self.df['Retorno_Ativo'] = self.df['Fechamento'].pct_change()

        self.df['Estrategia'] = self.df['Retorno_Ativo'] * self.df['Sinal'].shift(1)

        self.df['Saldo_Total'] = self.df['Estrategia'].cumsum()

#EXECUÇÃO DESTE PROTÓTIPO DO PROJETO

if __name__ == '__main__':
    maquina = Motor('historico_empresa.csv')

    #Processos separadamente
    maquina.aplicacao(tempo_curto=9, tempo_longo=21)
    maquina.calculo_retorno()

    print('--RESULTADO DO TESTE--')
    print('Últimos 5 dias de operação:')
    #Esta versão 1.0 ainda está sem o matplotlib

    print(maquina.df[['Fechamento', 'Sinal', 'Estrategia']].tail())

