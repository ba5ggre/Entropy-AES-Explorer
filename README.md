# Crypto Entropy Pro: Information Theory & Cryptography Tool

An advanced analytical dashboard built with **Streamlit** to demonstrate and evaluate Cryptography concepts through the lens of **Information Theory**. This tool provides a visual and quantitative analysis of how encryption affects data entropy and structural integrity.

# Key Features
- Entropy Analysis (Basic): Compare the Shannon Entropy of plaintext against AES-CBC ciphertext to visualize the increase in randomness.
- Avalanche Effect (Advanced): Demonstrate the "Avalanche Effect" by comparing two ciphertexts where the original inputs differ by only a small margin.
- Hamming Distance Measurement: Quantify the security of encryption algorithms by calculating the number of bit-wise differences between encrypted data.
- **Interactive Visualizations**: Dynamic frequency distribution charts and real-time bitstream comparison using Altair and Pandas.

# Cryptography Implementation
- Algorithm: AES (Advanced Encryption Standard) in CBC mode.
- Library: cryptography.hazmat primitives for high-performance processing.
- Key Management: Supports 128-bit (16 characters) user-defined keys.

# Tech Stack
- Language: Python
- Web Interface: Streamlit
- Security: Pyca/Cryptography
- Data Handling: Pandas & NumPy
- Graphics: Altair
