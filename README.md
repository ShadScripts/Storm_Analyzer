1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt

2. **Build and install Rust component:**
    cd rust_engine
    maturin build
    pip install target/wheels/rust_engine-*.whl
    cd ..
3. **Run**
    python main.py