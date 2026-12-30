# Multilingual Abstractive Text Summarization Using Transformers

![HTML](https://img.shields.io/badge/HTML-blue?style=for-the-badge&logo=html5)
![CSS](https://img.shields.io/badge/CSS-darkgreen?style=for-the-badge&logo=css)
![JAVASCRIPT](https://img.shields.io/badge/JAVASCRIPT-grey?style=for-the-badge&logo=javascript)
![PYTHON](https://img.shields.io/badge/PYTHON-orange?style=for-the-badge&logo=python)
![FASTAPI](https://img.shields.io/badge/FASTAPI-red?style=for-the-badge)
![mT5_small](https://img.shields.io/badge/mT5_small-purple?style=for-the-badge)
![HUGGING FACE](https://img.shields.io/badge/HUGGING%20FACE-gray?style=for-the-badge)
![PyTorch](https://img.shields.io/badge/PyTorch-teal?style=for-the-badge)
![VISUAL STUDIO](https://img.shields.io/badge/VISUAL%20STUDIO-yellow?style=for-the-badge&logo=vscode)

A web-based text summarization application that uses transformer-based Natural Language Processing (NLP) to generate concise, meaningful summaries from lengthy text. Developed using HTML, CSS, JavaScript, Python and FastAPI, the application integrates the **mT5-small multilingual transformer model** to explore abstractive summarization across multiple languages.

## Overview

With the increasing volume of digital information, manually reading and extracting key points from lengthy documents can be time-consuming. This project explores an automated approach to text summarization using transformer-based language models.

Unlike extractive summarization, which selects existing sentences from the input, abstractive summarization generates new sentences that convey the original text's essential meaning and context.

The application provides a simple web interface where users can submit text and receive an automatically generated summary through a connected backend API.

## Objectives

- Develop an automated text summarization application with multilingual capabilities.
- Integrate the mT5-small pretrained transformer model for abstractive summarization.
- Build a simple and accessible frontend for text input and summary output.
- Establish communication between the frontend and backend using FastAPI.
- Explore the model's summarization performance across different languages and text types.

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| NLP Model | Google mT5-small |
| ML Framework | Hugging Face Transformers, PyTorch |
| Development Environment | Visual Studio Code |

## Application Workflow

1. **Text Input:** The user enters lengthy text through the web interface.
2. **API Communication:** JavaScript sends the input text to the FastAPI backend.
3. **Model Processing:** The backend processes the input using the pretrained mT5-small transformer model.
4. **Summary Generation:** The model generates a shorter, context-aware version of the original text.
5. **Output Display:** The generated summary is returned to the frontend and displayed to the user.

## Key Features

- **Abstractive Summarization:** Generates new sentences instead of simply extracting existing text.
- **Multilingual Support:** Explores summarization across multiple languages through the mT5-small model.
- **Web-Based Interface:** Provides a straightforward interface for submitting text and viewing summaries.
- **API-Based Architecture:** Uses FastAPI to connect the frontend with the NLP model.
- **Automated Processing:** Reduces the manual effort involved in understanding lengthy text.

## Experimental Results & Observations

The application was tested with multilingual text inputs to explore the summarization capabilities of the mT5-small model.

Key observations:

- Generated meaningful and concise summaries for general text.
- Demonstrated multilingual text-processing capabilities.
- Maintained smooth communication between the frontend and backend.
- Showed limitations when processing highly technical or complex regional-language content.

## Limitations

- Summarization quality may vary depending on the language and complexity of the input.
- Highly technical content may require additional context preservation.
- Longer documents may require further optimization and improved input handling.
- Output quality depends on the capabilities and limitations of the pretrained model.

## Future Improvements

- Improve summarization quality for technical and domain-specific content.
- Enhance support for longer documents.
- Explore additional multilingual transformer models.
- Improve processing efficiency and response times.
- Introduce document upload and summarization capabilities.

## References & Resources

- [Google mT5-small – Hugging Face](https://huggingface.co/google/mt5-small)
- [Hugging Face Transformers Documentation](https://huggingface.co/docs/transformers)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [PyTorch Documentation](https://pytorch.org/docs/stable/)
- [mT5 Research Paper](https://arxiv.org/abs/2010.11934)

## Academic Project Information

**Project:** Automatic Text Summarization Using Transformers – Abstractive Summarization

**Academic Year:** 2025–2026  
**Programme:** Bachelor of Computer Applications (BCA), 5th Semester  
**Institution:** Assam down town University  
**Project Supervisor:** Manabjyoti Choudhary, Assistant Professor, FoCT

##Made by -

### Debashree Sinha

**Cybersecurity Learner | Building Strong Foundations in Networking, Linux & Python**

---

*Developed as an academic project exploring Natural Language Processing, transformer-based language models, and web application development.*
