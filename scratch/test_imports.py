import sys

print("Python Version:", sys.version)

try:
    import langchain_text_splitters
    print("SUCCESS: langchain_text_splitters imported successfully.")
except Exception as e:
    print("FAIL: langchain_text_splitters import failed:", str(e))

try:
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    print("SUCCESS: RecursiveCharacterTextSplitter imported successfully.")
except Exception as e:
    print("FAIL: RecursiveCharacterTextSplitter import failed:", str(e))

try:
    import chromadb
    print("SUCCESS: chromadb imported successfully.")
except Exception as e:
    print("FAIL: chromadb import failed:", str(e))

try:
    import docling
    print("SUCCESS: docling imported successfully.")
except Exception as e:
    print("FAIL: docling import failed:", str(e))

try:
    import transformers
    print("SUCCESS: transformers imported successfully.")
except Exception as e:
    print("FAIL: transformers import failed:", str(e))

try:
    import sympy
    print("SUCCESS: sympy imported successfully.")
    print("sympy.core:", getattr(sympy, 'core', None))
except Exception as e:
    print("FAIL: sympy import failed:", str(e))

try:
    from langchain_docling.loader import DoclingLoader
    print("SUCCESS: DoclingLoader imported successfully.")
except Exception as e:
    print("FAIL: DoclingLoader import failed:", str(e))
