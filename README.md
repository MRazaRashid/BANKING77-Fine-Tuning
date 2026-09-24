# BANKING77 AI Intent Classifier

A fine-tuned **DistilBERT** model for classifying customer banking queries into one of the **77 BANKING77 intents**.

## Project Overview

This project demonstrates the complete AI/ML workflow:

- Dataset preparation
- Pretrained model selection
- Fine-tuning
- Model evaluation
- Local model deployment
- REST API using FastAPI
- Web interface using Streamlit
- End-to-end testing

## Project Structure

```text
BANKING77-Fine-Tuning/
│
├── banking777_model/
│   ├── config.json
│   ├── model.safetensors
│   ├── tokenizer_config.json
│   ├── tokenizer.json
│   └── training_args.bin
│
├── Training/
│   └── banking77_finetuning.ipynb
│
├── app.py
├── frontend.py
├── requirements.txt
├── README.md
└── venv/
```

| File / Folder | Purpose |
|---|---|
| `Training/banking77_finetuning.ipynb` | Data preparation, fine-tuning and evaluation |
| `banking777_model/` | Saved fine-tuned model and tokenizer |
| `app.py` | FastAPI backend for inference |
| `frontend.py` | Streamlit web interface |
| `requirements.txt` | Python dependencies |
| `README.md` | Project documentation |

## Model

The project uses **DistilBERT (`distilbert-base-uncased`)**, a smaller and faster version of BERT that can be fine-tuned for text classification.

The pretrained model already contains general language knowledge. Fine-tuning adapts that knowledge to the BANKING77 classification task.

The final classifier predicts **77 banking intents**.

## Dataset

The project uses the **BANKING77** dataset created by PolyAI.

Dataset characteristics:

- 13,083 banking customer queries
- 77 intent categories
- English-language text
- 10,003 training examples
- 3,080 test examples

Examples of intents include card payment issues, cash withdrawal, transfers, lost cards, pending payments and balance updates.

## Fine-Tuning Process

```text
BANKING77 Dataset
        ↓
Data Cleaning
        ↓
Label Encoding
        ↓
Train / Validation Split
        ↓
DistilBERT Tokenization
        ↓
Fine-Tuning
        ↓
Model Evaluation
        ↓
Save Fine-Tuned Model
```

Main training settings:

```text
Learning rate: 2e-5
Batch size: 16
Epochs: 4
Maximum sequence length: 128
Weight decay: 0.01
```

## Requirements

Recommended:

- Python 3.10 or 3.11
- Windows, Linux or macOS
- Internet connection for installing dependencies
- GPU recommended for training

Local inference can run on CPU, although it may be slower.

## Installation

Open PowerShell in the project folder:

```powershell
cd "D:\My Projects\BANKING77-Fine-Tuning"
```

Create a virtual environment:

```powershell
python -m venv venv
```

Activate it:

```powershell
venv\Scripts\activate
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Running the FastAPI Backend

Make sure the virtual environment is activated.

Run:

```powershell
uvicorn app:app --reload
```

The API runs at:

```text
http://127.0.0.1:8000
```

The interactive Swagger API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

You can use `/docs` to send test requests to the `/predict` endpoint.

## API Example

Example request:

```json
{
  "text": "Why is my card payment still pending?"
}
```

Example response structure:

```json
{
  "text": "Why is my card payment still pending?",
  "predictions": [
    {
      "intent": "pending_card_payment",
      "confidence": 0.95
    }
  ]
}
```

The exact prediction and confidence scores depend on the fine-tuned model.

## Running the Streamlit Frontend

Keep the FastAPI server running and open a **second PowerShell terminal**.

Activate the virtual environment:

```powershell
cd "D:\My Projects\BANKING77-Fine-Tuning"
venv\Scripts\activate
```

Run the frontend:

```powershell
streamlit run frontend.py
```

Streamlit normally opens at:

```text
http://localhost:8501
```

The frontend sends the user's banking question to the FastAPI backend and displays the model's predictions.

## Complete System Workflow

```text
                 User
                   │
                   ▼
          Streamlit Frontend
             frontend.py
                   │
                   │ HTTP POST
                   ▼
            FastAPI Backend
                app.py
                   │
                   ▼
          Fine-Tuned DistilBERT
           banking777_model/
                   │
                   ▼
          Predicted Bank Intent
                   │
                   ▼
           Confidence Scores
                   │
                   ▼
          Streamlit Interface
```

## Training the Model

The fine-tuning notebook is located at:

```text
Training/banking77_finetuning.ipynb
```

It can be opened with Google Colab, Jupyter Notebook, JupyterLab or VS Code.

For faster training, a GPU is recommended.

After training, the model is saved to:

```text
banking777_model/
```

The folder should contain files such as:

```text
config.json
model.safetensors
tokenizer_config.json
tokenizer.json
training_args.bin
```

## Evaluation

The model should be evaluated on the held-out test dataset using metrics such as:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix

The notebook generates the actual evaluation results after training.

**Do not add invented metrics.** Replace the placeholders below with the values produced by your notebook:

```text
Test Accuracy: [ADD RESULT]
Weighted Precision: [ADD RESULT]
Weighted Recall: [ADD RESULT]
Weighted F1-score: [ADD RESULT]
```

## Testing

After starting FastAPI, open:

```text
http://127.0.0.1:8000/docs
```

Example questions:

```text
Why is my card payment pending?

I lost my bank card.

How can I change my PIN?

Why has my transfer not arrived?

I was charged a fee for withdrawing cash.

My balance has not updated after a transfer.
```

These can be used to demonstrate the complete end-to-end workflow.

## Troubleshooting

### Model not found / unrecognized model

Make sure `banking777_model` contains `config.json` and that `config.json` contains:

```json
"model_type": "distilbert"
```

Your current project uses:

```python
MODEL_DIR = "./banking777_model"
```

If you rename the model folder, update the path in `app.py` as well.

### API will not start

Activate the virtual environment:

```powershell
venv\Scripts\activate
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Then start the API:

```powershell
uvicorn app:app --reload
```

### Streamlit cannot connect to the API

Make sure FastAPI is running first:

```powershell
uvicorn app:app --reload
```

Then use a second terminal for:

```powershell
streamlit run frontend.py
```

## Assignment Requirements

| Requirement | Implementation |
|---|---|
| Research fine-tuning | Notebook / report |
| Select pretrained model | DistilBERT |
| Prepare dataset | BANKING77 preprocessing |
| Fine-tune model | Hugging Face Transformers |
| Evaluate model | Accuracy, Precision, Recall, F1 |
| Deploy locally | FastAPI |
| Create API/interface | FastAPI + Streamlit |
| Test workflow | API and frontend testing |
| Document implementation | README + notebook/report |

## Technologies Used

- Python
- PyTorch
- Hugging Face Transformers
- Hugging Face Datasets
- DistilBERT
- scikit-learn
- FastAPI
- Uvicorn
- Streamlit
- Pandas
- Matplotlib
- Seaborn

## Future Improvements

- Hyperparameter tuning
- Compare DistilBERT with other transformer models
- Add API validation and authentication
- Add logging and monitoring
- Improve frontend visualisations
- Handle queries outside the BANKING77 categories
- Deploy the application to a cloud platform

## Conclusion

This project demonstrates how a pretrained transformer model can be adapted to a specific real-world NLP task through fine-tuning.

DistilBERT is fine-tuned on BANKING77 to classify banking customer queries into 77 different intents. The resulting model is saved locally and exposed through a FastAPI REST API, while a Streamlit frontend provides a simple interface for interacting with the model.

The complete workflow is:

**Dataset preparation → Fine-tuning → Evaluation → Local deployment → API → User interface**
