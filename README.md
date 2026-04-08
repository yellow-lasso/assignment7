# Congressional Trade Disclosure Analysis Tool (Web Prototype – Assignment 7)

## Overview

This project marks the transition from a command-line interface (CLI) application to a web-based application using Flask. The purpose of this assignment is to create a minimal but functional web server that can serve content through a browser.

In this version, a basic Flask application has been implemented with a single route that returns a simple HTML response. This establishes the foundation for future assignments where user input, data persistence, and dynamic content will be integrated into a web interface.

---

## Features

This version of the application includes the following functionality:

### 1. Flask Web Server

- A Flask application is created using the `Flask` class.
- The application runs a local development server.
- The server listens for incoming HTTP requests.

---

### 2. Root Route (`/`)

- A route is defined for the root URL (`/`).
- When a user navigates to the root URL, the application returns a simple HTML response.
- The response confirms that the web server is running successfully.

---

## Running the Application

### 1. Install Flask

If Flask is not already installed, install it using:

```bash
pip install flask