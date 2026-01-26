import pendulum
import pandas as pd
from airflow                                     import DAG
from os.path                                     import join
from airflow.macros                              import ds_add
from airflow.providers.standard.operators.bash   import BashOperator
from airflow.providers.standard.operators.python import PythonOperator

with DAG(
    'dados_climaticos',
    start_date=pendulum.datetime(2025, 12, 29, tz="UTC"),
    schedule='0 0 * * 1',
) as dag:

    tarefa_1 = BashOperator(
        task_id = 'cria_pasta',
        bash_command = 'mkdir -p "/home/ejunior/estudos/dados/apache_airflow/semana_{{data_interval_end.strftime("%Y-%m-%d")}}"'
    )

    def extrai_dados(data_interval_end):
        city = 'Curitiba'
        key  = 'S59YWTEH75Z5DWZTBYHANKSZG'
        URL  = join('https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/',
                f'{city}/{data_interval_end}/{ds_add(data_interval_end, 7)}?unitGroup=metric&include=days&key={key}&contentType=csv')

        dados = pd.read_csv(URL)

        file_path = f'/home/ejunior/estudos/dados/apache_airflow/semana_{data_interval_end}/'

        dados.to_csv(file_path + 'dados_brutos.csv')
        dados[['datetime', 'tempmin', 'temp', 'tempmax']].to_csv(file_path + 'temperaturas.csv')
        dados[['datetime', 'description', 'icon']].to_csv(file_path + 'condicoes.csv')
    
    tarefa_2 = PythonOperator(
        task_id         = 'extrai_dados',
        python_callable = extrai_dados,
        op_kwargs       = {'data_interval_end': '{{data_interval_end.strftime("%Y-%m-%d")}}'}
    )
    
    tarefa_1 >> tarefa_2