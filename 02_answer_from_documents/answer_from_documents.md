# Answer from Your Own Documents

This lesson teaches a small retrieval-augmented generation system, usually called RAG. The chat model does not know the leave rule, the password rule, the kettle steps, or the room rent. Those facts live in text files. The notebook finds the closest file, then asks the model to answer from that file.

The notebook is `01_search_and_answer.ipynb`. The chat client comes from `load_chat_client()`, the same helper lesson 1 uses. Read this page first, then run the notebook from top to bottom.

Before you start:

- Ollama is running.
- `qwen3:4b` is downloaded. That model writes the answer.
- `nomic-embed-text` is downloaded. That model turns text into numbers.

Download the embedding model, then check that it is listed:

```bash
ollama pull nomic-embed-text
ollama list
```

## Why the model needs your files

A chat model answers from patterns it learned earlier. It does not have your kettle manual. If you ask "What button starts the kettle?" with no extra text, the model can only guess.

RAG adds one step before the answer:

```text
question
   |
   v
compare the question with each note
   |
   v
keep the closest note
   |
   v
send the note and the question to the chat model
   |
   v
answer
```

The model still does not remember the file later. The notebook sends the chosen note again on every question.

## The four notes

The notes are short on purpose. Each file is one topic.

| File | What a matching question sounds like |
| --- | --- |
| `knowledge/leave_policy.txt` | How many paid leave days do staff get? |
| `knowledge/password_rules.txt` | How often must a password be changed? |
| `knowledge/kettle_manual.txt` | What button starts the kettle? |
| `knowledge/room_rental.txt` | When is the room rent due? |

This question matches none of them: "What time does the school bus arrive?"

## Step 1. Turn text into numbers

An embedding model reads a sentence and returns a long list of numbers. For `nomic-embed-text`, that list has 768 numbers. The list is called a vector.

```text
"An apple is a sweet fruit."
        |
        v
[0.02, -0.11, 0.08, ... 768 numbers]
```

Two sentences with a similar meaning get vectors that point in a similar direction. The notebook does not read those 768 numbers one by one. It compares their directions.

## Step 2. Compare two vectors

Cosine similarity measures the angle between two vectors.

```text
score = dot(vector A, vector B) / (length of A * length of B)
```

| Score | Usual meaning in this lesson |
| --- | --- |
| near 1 | almost the same meaning |
| around 0.6 | related, but not the same |
| around 0.4 | different topics |
| near 0 | the vectors point apart |

A different topic does not fall to 0.1. This model keeps ordinary sentences closer than that. Judge a score by comparing it with the other scores from the same question. The closest note wins. The number alone is not a percentage.

Try these three sentences against "An apple is a sweet fruit."

| Sentence | What you should see |
| --- | --- |
| An apple is a tasty fruit. | highest score |
| A banana is a yellow fruit. | middle score |
| The library closes at six. | lowest score |

## Step 3. Embed the notes once

Each file is embedded once and stored in a dictionary.

```text
leave_policy.txt     -> vector
password_rules.txt   -> vector
kettle_manual.txt    -> vector
room_rental.txt      -> vector
```

A new question is embedded by itself. Then the notebook scores that one question vector against the four stored vectors.

```text
"How many paid leave days do staff get?"
        |
        +--> leave_policy.txt      highest
        +--> password_rules.txt
        +--> kettle_manual.txt
        +--> room_rental.txt       lower
```

The file with the highest score is the retrieved document.

## Step 4. Use the note only when it is close enough

A highest score is not always a useful score. For the school-bus question, one of the four files will still be the highest, but that file does not contain the answer.

The notebook uses a cutoff of 0.5.

```text
best score above 0.5
    send the winning note plus the question

best score at or below 0.5
    send the question alone
```

0.5 is a teaching choice, not a law. If a good question falls below it, lower the cutoff and look at the printed scores again.

## Step 5. Build the prompt

When the score passes the cutoff, the prompt contains both parts:

```text
Answer using only the note.
If the note does not say, answer that you do not know.

Note:
<text of the winning file>

Question:
<what the student asked>
```

The chat model then writes the reply. Retrieval chooses the note. The chat model writes the sentence.

## Lesson order

1. Load the settings and create the client.
2. Embed one sentence and see that the result is a list of 768 numbers.
3. Compare a similar sentence, a related sentence, and an unrelated sentence.
4. Load the four notes and embed each file.
5. Score one matching question against every file.
6. Score the school-bus question and see that the best file is still a weak match.
7. Answer with the note only when the best score is above 0.5.
8. Run the question loop and stop it with `quit`.
