{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "46ff668b-c0cb-4b2d-8206-581e559d47fa",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Requirement already satisfied: fastapi in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (0.121.1)\n",
      "Requirement already satisfied: starlette<0.50.0,>=0.40.0 in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (from fastapi) (0.49.3)\n",
      "Requirement already satisfied: pydantic!=1.8,!=1.8.1,!=2.0.0,!=2.0.1,!=2.1.0,<3.0.0,>=1.7.4 in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (from fastapi) (2.12.4)\n",
      "Requirement already satisfied: typing-extensions>=4.8.0 in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (from fastapi) (4.15.0)\n",
      "Requirement already satisfied: annotated-doc>=0.0.2 in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (from fastapi) (0.0.3)\n",
      "Requirement already satisfied: annotated-types>=0.6.0 in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (from pydantic!=1.8,!=1.8.1,!=2.0.0,!=2.0.1,!=2.1.0,<3.0.0,>=1.7.4->fastapi) (0.6.0)\n",
      "Requirement already satisfied: pydantic-core==2.41.5 in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (from pydantic!=1.8,!=1.8.1,!=2.0.0,!=2.0.1,!=2.1.0,<3.0.0,>=1.7.4->fastapi) (2.41.5)\n",
      "Requirement already satisfied: typing-inspection>=0.4.2 in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (from pydantic!=1.8,!=1.8.1,!=2.0.0,!=2.0.1,!=2.1.0,<3.0.0,>=1.7.4->fastapi) (0.4.2)\n",
      "Requirement already satisfied: anyio<5,>=3.6.2 in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (from starlette<0.50.0,>=0.40.0->fastapi) (4.11.0)\n",
      "Requirement already satisfied: idna>=2.8 in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (from anyio<5,>=3.6.2->starlette<0.50.0,>=0.40.0->fastapi) (3.7)\n",
      "Requirement already satisfied: sniffio>=1.1 in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (from anyio<5,>=3.6.2->starlette<0.50.0,>=0.40.0->fastapi) (1.3.0)\n",
      "Note: you may need to restart the kernel to use updated packages.\n"
     ]
    }
   ],
   "source": [
    "pip install fastapi"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "874e387a-3f36-4426-ba4d-4af71ea54be3",
   "metadata": {},
   "outputs": [],
   "source": [
    "from fastapi import FastAPI"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "5bada4b5-4412-405d-a69f-3bf7802e9119",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Requirement already satisfied: uvicorn in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (0.38.0)\n",
      "Requirement already satisfied: click>=7.0 in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (from uvicorn) (8.1.8)\n",
      "Requirement already satisfied: h11>=0.8 in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (from uvicorn) (0.16.0)\n",
      "Requirement already satisfied: colorama in c:\\users\\deepankar mali\\anaconda3\\lib\\site-packages (from click>=7.0->uvicorn) (0.4.6)\n",
      "Note: you may need to restart the kernel to use updated packages.\n"
     ]
    }
   ],
   "source": [
    "pip install uvicorn"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "4c4fdbc8-a13c-4f52-b0bb-f463956db5f4",
   "metadata": {},
   "outputs": [],
   "source": [
    "app = FastAPI()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "b6b02929-4a70-4a91-b1c8-cfc14da1246a",
   "metadata": {},
   "outputs": [],
   "source": [
    "@app.get('/items/{item_id}')\n",
    "def read_item(item_id:int):\n",
    "    return {'item_id':item_id}"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "6e5d8ceb-34f5-44f5-987b-3c0cf8218f34",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "{'item_id': 1}"
      ]
     },
     "execution_count": 9,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "read_item(1)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "e5d005bc-5786-4267-866b-76a6230c75d4",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
