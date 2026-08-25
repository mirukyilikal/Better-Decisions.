# AwoVet Offline: AI Livestock Health Assistant for Rural Africa

## 1. Problem

Livestock diseases are a major challenge for farmers across Ethiopia and many African countries. Rural livestock owners often have limited access to veterinarians, unreliable internet connectivity, and insufficient animal health information.

As a result, disease outbreaks may go unrecognized until they become severe, leading to animal deaths, reduced productivity, and economic losses.

AwoVet Offline was developed to provide livestock health guidance directly on low-cost laptops without requiring internet access. The target users are:

* Livestock farmers
* Animal health extension workers
* Veterinary field assistants
* Agricultural development organizations

The system focuses on practical field support for common livestock symptoms such as diarrhea, respiratory disease, fever, weakness, and loss of appetite.

---

## 2. Design Decisions

### Base Model

The system uses the Phi3 Mini language model running locally through Ollama.

Model specifications:

* Model: Phi3 Mini
* Parameters: 3.8 Billion
* Quantization: Q4_0
* Runtime: Ollama
* Inference Device: CPU

### Why Phi3 Mini?

Phi3 Mini was selected because:

* It provides strong reasoning performance for its size.
* It can operate on budget hardware.
* It supports offline deployment.
* It has lower memory requirements than larger models.

### Why Q4_0 Quantization?

The Q4_0 quantized version was chosen because it reduces memory consumption while maintaining acceptable response quality.

Alternative larger models were considered but would require more RAM and longer inference times, making them less suitable for the ADTC 8 GB laptop target.

### Application Design

The application consists of:

* Frontend interface built with HTML, CSS, and JavaScript
* FastAPI backend
* Ollama local inference engine
* Local storage for case history
* Offline knowledge guide
* English and Amharic user interface support
* Amharic voice input support (browser speech recognition)

The AI generates:

* Risk Level
* Possible Disease
* Recommended Action
* Reason

using practical livestock health guidance.

---

## 3. Constraints

### Hardware Constraints

The challenge targets low-resource laptops with approximately 8 GB RAM.

To meet this requirement:

* A compact 3.8B parameter model was selected.
* Q4_0 quantization was used.
* CPU-only inference was used without requiring a dedicated GPU.

### Connectivity Constraints

Many rural communities experience unreliable internet access.

To address this:

* AI inference runs locally through Ollama.
* Saved cases are stored locally.
* Knowledge resources remain available offline.

Only browser-based speech recognition requires internet connectivity.

### Data Constraints

The project was developed without access to large proprietary veterinary datasets.

Therefore:

* Prompt engineering was used.
* Outputs were constrained to practical field advice.
* Responses were limited to short, actionable recommendations.

---

## 4. Benchmarks

Development Environment:

* Windows Laptop
* CPU-based inference
* Ollama Runtime
* Phi3 Mini Q4_0

Observed Results:

### Model Information

* Model Size Loaded: Approximately 3.9 GB
* Parameters: 3.8B
* Quantization: Q4_0

### Memory Usage

Observed Ollama memory usage:

* Approximately 31.6 MB process memory during testing
* Model loaded size reported by Ollama: 3.9 GB

### Inference Performance

The system successfully generated livestock health recommendations locally without cloud services.

Typical response time:

* Approximately 5–20 seconds depending on prompt complexity and CPU load.

### Functional Testing

The following scenarios were tested:

1. Young cattle with diarrhea
2. Respiratory disease symptoms in cattle
3. Fever and weakness cases
4. English interface
5. Amharic interface
6. Local case storage
7. Offline operation

All test scenarios produced valid livestock health assessments.

---

## Conclusion

AwoVet Offline demonstrates that practical livestock health assistance can be delivered using a locally deployed language model on budget hardware. By combining offline AI inference, multilingual support, and simple field-focused workflows, the system helps improve access to livestock health guidance for farmers and animal health workers in low-connectivity environments across Africa.
