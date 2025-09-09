# Recon CLI Tool

Recon CLI is a command-line interface tool designed to automate basic reconnaissance tasks such as DNS lookup, subdomain enumeration, WHOIS lookup, and HTTP header checks. This tool is aimed at security professionals and enthusiasts who want to gather information about domains quickly and efficiently.

## Features

- **DNS Lookup**: Perform DNS lookups to retrieve IP addresses associated with a domain.
- **Subdomain Enumeration**: Discover subdomains associated with a given domain using various techniques.
- **WHOIS Lookup**: Retrieve WHOIS information for a domain, including registration details and contact information.
- **HTTP Header Checks**: Fetch and display HTTP headers for a specified domain.

## Installation

To install the required dependencies, navigate to the project directory and run:

```
pip install -r requirements.txt
```

## Usage

To run the Recon CLI tool, execute the following command in your terminal:

```
python src/main.py
```

Once the tool is running, you will be presented with a menu of options. Simply enter the number corresponding to the task you wish to perform and follow the prompts.

## Example

1. Start the tool:
   ```
   python src/main.py
   ```

2. Select an option from the menu:
   ```
   1. DNS Lookup
   2. Subdomain Enumeration
   3. WHOIS Lookup
   4. HTTP Header Check
   ```

3. Enter the domain you want to investigate when prompted.

## Contributing

Contributions are welcome! If you have suggestions for improvements or new features, please feel free to submit a pull request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.