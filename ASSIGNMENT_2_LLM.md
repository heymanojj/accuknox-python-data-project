# Assignment 2 — LLM, Deep Learning, AI and ML

## Self-rating

I rate myself as follows:

| Area | Rating | Reason |
|---|---|---|
| Artificial Intelligence | B | I know the fundamentals of AI and can undertake basic tasks (with assistance). |
| Machine Learning | C | I have some knowledge of Machine Learning but do not have much experience of developing Machine Learning models. |
| Deep Learning | C | I know the fundamentals of 'neural networks' used in Deep Learning but do not have much experience of working with them. |
| Large Language Models | B | I know the fundamentals of Large Language Models and can work with their APIs – I can develop basic applications (with assistance). |

## Components of an LLM chatbot

An LLM chatbot comprises a number of components which enable it to analyse a user's query and produce an appropriate response.

The components are:

### User interface

Users use this component to ask questions and obtain answers from a chatbot. For example, a web-site, mobile phone app and/or social media platform can be used.

### Backend

The backend links the 'user interface' and 'language model'. It receives a user's query and analyses this query. It then controls the production of responses.

### Large Language Model (LLM)

The LLM analyses a user's query and produces responses that resemble human responses.

### Prompt engineering

Instructions are given to the LLM to control its behaviour and determine its function. These instructions assist the LLM to produce good quality responses.

### Conversation memory

Previously exchanged information is stored in this component. The chatbot uses this information to assist it in producing appropriate responses.

### Knowledge base

This component contains information (for example, documents and Frequently Asked Questions, and/or company information) which can be used by the chatbot to answer a user's query.

### Retrieval

The retrieval component searches the 'knowledge base' for information and provides it to the LLM prior to producing a response.

### Security and monitoring

This component assists in securing information relating to users and controlling any problems associated with the chatbot. It also enables the performance of the chatbot to be analysed.

## Process

A user uses the 'user interface' of a chatbot to ask a question. The 'backend' then receives this question and examines previously exchanged information. If further information is needed, the 'retrieval' component will search the 'knowledge base' and locate appropriate information. The 'backend' then provides the user's query, the information and instructions to the LLM. The LLM then produces a response which is sent back to the user via the 'user interface'.

This process is known as Retrieval-Augmented Generation (RAG) where information is obtained and provided to the LLM.

## Vector databases

A vector database stores information (for example, text, images and/or documents) as 'vectors' (or 'embeddings').

Vectors enable information to be analysed according to its meaning – rather than simply analysing information based on matching particular words.

Example:

Two questions are shown below:

'How do I reset my password?'

'I have forgotten my password – how do I produce a new one?'

Whilst the wording of these questions differs, their meanings are similar. A vector database can recognise this and obtain relevant information.

### How vector databases work

1. Information (from documents) is gathered and split into parts.
2. An 'embedding' model is used to convert these parts into numerical vectors.
3. Both the vectors and associated text are then stored in a vector database.
4. A user's query is also converted into a vector.
5. Vectors in the database are analysed to identify those most similar to the user's query vector.
6. The most appropriate of these vectors are provided to the LLM to produce an appropriate response for the user.

## College 'FAQ' chatbot

I intend to develop a chatbot for a college which will provide information about admission, fees, exams, attendance and placements.

For this project I would use ChromaDB.

### Reasons for using ChromaDB

ChromaDB can easily be used with Python and is appropriate for both small and medium-sized projects. It allows information (as vector 'embeddings') to be stored and searched. Furthermore, ChromaDB can be used on a local computer – which will assist me with developing and testing my application. Therefore, ChromaDB is a good option for developing a prototype application without having to manage an extensive database system. However, if my application develops and I require more extensive facilities to support large-scale production of my application, I would also consider using other vector database systems such as Pinecone.

## Summary

Vector databases can be used to obtain information (based on its meaning) which is relevant to an application. They are particularly helpful for chatbots which require information from specified documents and/or a knowledge base to answer users' queries.
