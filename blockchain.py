"""
Genesis block
{
    index:0,
    timestamp: current_time,
    data: "I am genesis block",
    proof: 3,
    previous_hash: "0"
} -> hash() -> 2343aaa
{
    index:1,
    timestamp: current_time,
    data: " hello world!",
    proof: 234234,
    previous_hash: 98723ffe
}
{
    index:2,
    timestamp: current_time,
    data: " hello again",
    proof: 239487234,
    previous_hash: 98723ffe,
}
"""

import datetime as dt
import hashlib
import json

class Blockchain:

    def __init__(self) -> None:
        self.chain = list()
        genesis_block = self._create_block(data="I am genesis block", proof=1, previous_hash="0", index=1)

        self.chain.append(genesis_block)

    def mine_block(self, data:str) -> dict:
        previous_block = self.get_previous_block()
        previous_proof = previous_block["proof"]
        index = len(self.chain) + 1
        proof = self._proof_of_work(previous_proof, index, data)
        previous_hash = self._hash(block=previous_block)
        block = self._create_block(data=data, proof=proof, previous_hash=previous_hash, index=index)
        self.chain.append(block)
        return block

    def _hash(self, block:dict) -> str:
        """
        Hash a block and return the cryptographic hash of the block
        """
        encoded_block = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(encoded_block).hexdigest()

    def _to_digest(self, new_proof:int, previous_proof:int, index:int, data:str) -> bytes:
        to_digest = str(new_proof**2 - previous_proof**2) + data + str(index)
        return to_digest.encode()


    def _proof_of_work(self, previous_proof:str, index:int, data:str) -> int:
        new_proof = 1
        check_proof = False
        while not check_proof:
            to_digest = self._to_digest(new_proof, previous_proof, index, data)
            hash_value = hashlib.sha256(to_digest).hexdigest()
  
            #print(new_proof)
            if hash_value[:4] == "0000":
                check_proof = True
            else:
                new_proof += 1
        return new_proof

    def get_previous_block(self) -> dict:
        return self.chain[-1]

        pass
        

    def _create_block(self, data:str ,proof:int, previous_hash:str, index:int) -> dict:
        block = {
            "index": index,
            "timestamp": str(dt.datetime.now()),
            "data": data,
            "proof": proof,
            "previous_hash": previous_hash
        }

        return block
    

    def is_chain_valid(self) -> bool:
        current_block = self.chain[0]
        block_index = 1

        while block_index < len(self.chain):
            next_block = self.chain[block_index]
            if next_block["previous_hash"] != self._hash(current_block):
                return False
            
            current_proof = current_block["proof"]
            next_index = next_block["index"]
            next_data = next_block["data"]
            next_proof = next_block["proof"]
            hash_value= hashlib.sha256(self._to_digest(new_proof=next_proof, previous_proof=current_proof, index=next_index, data=next_data)).hexdigest()
            if hash_value[:4] != "0000":
                return False
            current_block = next_block
            block_index += 1
        return True