import pwn
import json

from Crypto.Util.number import long_to_bytes
import codecs
import base64

from typing import Any, Union, Callable, TypedDict

class Response(TypedDict):
  type: str
  encoded: Union[str, list[int]]
DecodeFunc = Callable[[Any], str]

DECODING_FUNCS: dict[str, DecodeFunc] = {
  "base64": lambda string: base64.decodebytes(string.encode('utf-8')).decode('utf-8'),
  "hex": lambda string: bytes.fromhex(string).decode('utf-8'),
  "rot13": lambda string: codecs.decode(string, 'rot13'),
  "bigint": lambda string: long_to_bytes(int(string, 16)).decode('utf-8'),
  "utf-8": lambda ints: ''.join(chr(i) for i in ints)
}

class Connection:
  def __init__(self):
    self.r = pwn.remote(
      host="socket.cryptohack.org",
      port=13377,
      level="debug"
    )
  
  def recieve(self) -> Response:
    line: bytes = self.r.recvline()
    return json.loads(line)
  
  def send(self, decoded: str) -> None:
    request: bytes = json.dumps(
      {"decoded": decoded}
    ).encode()
    self.r.sendline(request)

class Manager:
  def __init__(self):
    self.connection = Connection()

  def get_info(self) -> Response:
    return self.connection.recieve()

  def complete_level(self, response: Response) -> Response:
    type: str = response["type"]
    decode: Callable[[Any], str] = DECODING_FUNCS[type]
    encoded: Any = response["encoded"]
    result: str = decode(encoded)

    self.connection.send(result)
    return self.connection.recieve()

m = Manager()
response: Response = m.get_info()
for i in range(100):
  print("* TRIAL", i)
  response = m.complete_level(response)
