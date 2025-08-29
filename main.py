from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Any
import re

app = FastAPI()

 
class InputData(BaseModel):
    data: List[Any]
 
FULL_NAME = "john_doe"
DOB = "17091999"
EMAIL = "john@xyz.com"
ROLL_NUMBER = "ABCD123"

@app.get("/")
async def root():
    return {"message": "BFHL API is running successfully"}

@app.post("/bfhl")
async def bfhl_endpoint(input_data: InputData):
    try:
        data = input_data.data

 
        even_numbers = []
        odd_numbers = []
        alphabets = []
        special_characters = []
        sum_numbers = 0

        for item in data:
            if re.fullmatch(r'\d+', str(item)):  
                num = int(item)
                sum_numbers += num
                if num % 2 == 0:
                    even_numbers.append(str(num))
                else:
                    odd_numbers.append(str(num))
            elif re.fullmatch(r'[a-zA-Z]+', str(item)):   
                alphabets.append(str(item).upper())
            else:  
                special_characters.append(str(item))

       
        concat_string = "".join(alphabets)[::-1]
        alt_caps = ""
        for i, ch in enumerate(concat_string):
            alt_caps += ch.upper() if i % 2 == 0 else ch.lower()

        response = {
            "is_success": True,
            "user_id": f"{FULL_NAME.lower()}_{DOB}",
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": str(sum_numbers),
            "concat_string": alt_caps
        }

        return response

    except Exception as e:
        return {
            "is_success": False,
            "message": str(e)
        }
