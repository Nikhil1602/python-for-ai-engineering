# What is an API?

## What is it?
An **API** (Application Programming Interface) lets one program talk to another.
A **web API** is a URL you send a request to, and it sends back data, usually as **JSON**.

```
Your Python code  --- request --->  Server (e.g. weather service, OpenAI)
                  <-- response ---  JSON data
```

## Why do we need it?
You don't have to build everything yourself. You can get weather data, translate text,
or ask a large language model a question — just by calling an API.

## Key words
| Word | Meaning |
|------|---------|
| **Endpoint** | The URL you call, e.g. `https://api.example.com/users` |
| **GET** | "Give me data" |
| **POST** | "Here is data, please process it" (e.g. send a prompt to an LLM) |
| **Status code** | `200` = OK, `404` = not found, `401` = not authorised, `500` = server error |
| **Headers** | Extra info sent with a request, like your API key |
| **API key** | A secret password that identifies you to the API |

## How to install the `requests` library
```bash
pip install requests
```

## Real-world usage
AI engineers call APIs constantly: LLM APIs (Anthropic, OpenAI), Hugging Face models,
vector databases, and their own model-serving APIs.
