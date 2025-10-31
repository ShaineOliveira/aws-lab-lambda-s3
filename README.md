# AWS Lambda e S3 Automatizados

##  Descrição

Este laboratório tem como objetivo consolidar seus conhecimentos em **tarefas automatizadas com AWS Lambda Function e Amazon S3**.  
O entregável é um repositório organizado contendo **anotações, exemplos de código e insights adquiridos durante a prática**, servindo como material de apoio para estudos e futuras implementações.

---

##  Objetivos do Laboratório

- Criar uma **função Lambda** automatizada para processar eventos do Amazon S3.  
- Compreender o **modelo de execução sem servidor (serverless)** da AWS.  
- Configurar **gatilhos (triggers)** para que uploads no S3 disparem a execução da função.  
- Registrar logs e monitorar a execução com **Amazon CloudWatch Logs**.

---

##  Arquitetura da Solução

A automação deste laboratório segue o seguinte fluxo:

```text
[Usuário] → [Upload de arquivo no S3] → [Evento S3 Trigger] → [AWS Lambda] → [CloudWatch Logs]

- O usuário faz upload de um arquivo para um bucket S3.
- O S3 envia um evento de notificação para a função Lambda.
- A Lambda é executada automaticamente, processando o arquivo.
- Os resultados e logs são armazenados no Amazon CloudWatch.

````
