<h1>Ranking de Vendas - Análise e Envio por E-mail</h1>

Este projeto tem como objetivo calcular o faturamento total de várias lojas, gerar um ranking de vendas e enviar este ranking por e-mail para a diretoria de forma automatizada.

<h3>Etapas do Projeto</h3>

1. **Leitura de Arquivos**: O projeto começa lendo todos os arquivos da pasta, onde cada arquivo corresponde a uma loja e contém dados sobre suas vendas.
2. **Cálculo do Faturamento**: Para cada loja, o faturamento é calculado somando todos os valores da coluna de vendas no arquivo Excel correspondente.
3. **Criação do Ranking**: Com os faturamentos de todas as lojas, um ranking é criado com base no faturamento total, organizando as lojas de forma decrescente.
4. **Envio por E-mail**: Após a criação do ranking, o sistema envia uma mensagem por e-mail para a diretoria com o ranking gerado como corpo da mensagem.

<h3>Estrutura do Projeto</h3>

A estrutura do projeto é composta pelos seguintes arquivos:

* **`ranking_vendas.py`**: Script principal que realiza a leitura dos arquivos, cálculo do faturamento, criação do ranking e envio do e-mail.
* **`chave.py`**: Arquivo onde deve ser armazenada a senha do e-mail utilizado para enviar a mensagem (não deve ser compartilhado publicamente).
* **Arquivos `.xlsx`**: Arquivos de dados das lojas, cada um contendo uma planilha com as vendas realizadas em cada loja.

<h3>Pré-requisitos</h3>

Certifique-se de ter os seguintes pacotes Python instalados:

* `pandas`: Para manipulação dos dados em Excel.
* `yagmail`: Para envio de e-mails de forma simplificada.

Você pode instalar as dependências usando o seguinte comando:

```bash
pip install pandas yagmail
```

<h3>Como Usar</h3>

1. Estrutura de Arquivos

Certifique-se de que os arquivos Excel das lojas estejam na mesma pasta que o script Python e sigam o formato `Loja <Cidade>.xlsx` (exemplo: `Loja SP.xlsx`, `Loja Rio.xlsx`, etc.).

A planilha de cada loja deve ter uma coluna chamada "Vendas", que contém os valores de vendas.

 2. Configuração do E-mail

No arquivo `chave.py`, defina a variável `senha` com a senha do seu e-mail:

```python
senha = "sua_senha_aqui"
```

3. Executando o Script

Para rodar o script, basta executar o arquivo Python:

```bash
python ranking_vendas.py
```

O script irá gerar o ranking de vendas e enviá-lo para o e-mail configurado na variável `usuario`.

4. E-mail Enviado

O e-mail enviado terá o seguinte formato:

```
Prezados,
Segue em anexo o ranking de vendas das Lojas:
Ranking:

Loja DF - R$5,000.00
Loja SP - R$4,200.00
Loja Rio - R$3,800.00
...

Qualquer dúvida, estou à disposição.
Att.,
Tatiane
```

<h3>Melhorias Futuras</h3>

* Adicionar anexos no e-mail com os arquivos das lojas.
* Implementar a funcionalidade de envio para múltiplos destinatários.
* Automatizar a execução do script em intervalos específicos usando agendadores como o cron (Linux) ou Task Scheduler (Windows).

<h3>Contribuição</h3>

Sinta-se à vontade para contribuir para este projeto. Para contribuir, basta realizar um fork deste repositório, fazer suas alterações e enviar um pull request.

 <h3>Licença</h3>

Este projeto é de código aberto, distribuído sob a licença MIT.
