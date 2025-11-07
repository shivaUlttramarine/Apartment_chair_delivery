# Apartment And Chair Delivery Limited - Chair Counting Tool

This is a command line tool to automatically count the different types of chairs in an apartment plan, as well as the count per room, from legacy  floor plans.

## Problem Description

Apartment And Chair Delivery Limited needs to:
- Read old-style  apartment floor plans.
- Identify and count the following chair types:
  - `W`: Wooden chair
  - `P`: Plastic chair
  - `S`: Sofa chair
  - `C`: China chair
- Aggregate and print out:
  - The total number of each chair type
  - The per-room count of chair types (alphabetically sorted by room name)

Sample Output:
```
total:
W: 3, P: 2, S: 0, C: 0
living room:
W: 3, P: 0, S: 0, C: 0
office:
W: 0, P: 2, S: 0, C: 0
```

## Files

- `main.py`: The main program that reads the apartment ASCII map, analyzes the layout, and outputs the required chair counts.
- `data/rooms.txt`: Example input plan using the legacy ASCII format.
- `data/task_en.txt`: Problem description.

## Usage

1. **Install prerequisites**  
   Requires Python 3.6 or higher.  
   You need `pandas`:
   ```
   pip install pandas
   ```
   
   or I use uv usaully:
   install UV
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```
   create environment
   ```bash
   uv venv
   uv init
   uv sync
   ```
   
   

2. **Make sure the input file exists**  
   Ensure `data/rooms.txt` contains the apartment plan.

3. **Run the tool**
   ```
   python main.py  
   # or
   uv run main.py
   ```

   The output will be printed exactly in the format the old system expects.

## Code Structure

- The script loads the ASCII plan, processes room boundaries, detects room names, and counts the different chairs.
- Output is sorted by room name alphabetically.
- Outputs go to stdout; per-room plan files will also be written to `data/output/`.

## Notes

- The ASCII room map should follow the format in `rooms.txt`, with room names in parentheses (e.g., `(office)`).
- All code lives in `main.py`.

## Example

The provided `rooms.txt` will generate an output listing the total chair counts as well as breakdowns per room.
For further details on the algorithm, see comments in `main.py`.

