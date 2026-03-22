from fastapi import FastAPI
from fastapi import HTTPException
import blockchain
blockchain = blockchain.Blockchain()

app= FastAPI()

@app.post("/mine-block/")
def mine_block(data: str):
    if not blockchain.is_chain_valid():
        return HTTPException(status_code=400, detail="The blockchain is Invalid")
    
    block = blockchain.mine_block(data=data)
    return block

@app.get("/blockchain/")
def get_blockchain():
    if not blockchain.is_chain_valid():
        return HTTPException(status_code=400, detail="The blockchain is invalid")
    
    chain = blockchain.chain
    return chain

@app.get("/validate")
def is_blockchain_valid():
    return blockchain.is_chain_valid()
