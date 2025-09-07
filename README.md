1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt

2. **Build and install Rust component:**
   ```bash
    cd rust_engine
    maturin build
    pip install target/wheels/rust_engine-*.whl
    cd ..
4. **Run**
   ```bash
    python main.py
