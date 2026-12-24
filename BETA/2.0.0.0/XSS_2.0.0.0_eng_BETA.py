
#============================================================

#XSS SYS

#Project: XSS SYS

#Developer: DEX

#GitHub: https://github.com/DexCode12

#Repository: https://github.com/DexCode12/XSS-SYS

#Contact: [YOUR EMAIL ADDRESS]

#Version: 2.0.0.0 BETA

#License: Apache License 2.0

#SPDX-License-Identifier: Apache-2.0

#Copyright 2026 DEX

#This project is licensed under the Apache License,

#Version 2.0.

#You may obtain a copy of the License at:

#https://www.apache.org/licenses/LICENSE-2.0

#Original copyright and license notices must be preserved.

#Modified files must clearly indicate their changes.

#============================================================



import secrets
import time
#decode
script_be = ""
text = ""
permanent_memory = []
alphabet = "AaCcDdEeFf"
temporary_memory = []
indexx_g = []
conclusion = []
indexx_k = []
#encode
utf8 = r"""!#$%&'"()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_`abcdefghijklmnopqrstuvwxyz{|}~ÇçĞğİıÖöŞşÜü¡¢£¤¥¦§¨©ª«¬®¯°±²³´µ¶·¸¹º»¼½¾¿ÀÁÂÃÄÅÆÈÉÊËÌÍÎÏÐÑÒÓÔÕ×ØÙÛÝÞßàáâãäåæèéêëìíîïðñòóôõ÷øùúûýþÿĀāĂăĄąĆćĈĉĊċČčĎďĐđĒēͰͱͲͳʹ͵Ͷͷͺͻͼͽ;Ϳ΄΅Ά·ΈΉΊΌΎΏΑΒΔΕΖΗΙΚΛΜΧ‒–—―‖‗‘’‚‛“”„‟•‣․‥…‧‰‱′″‴‵‶‷‸‹›※‼‽‾‿⁀⁁⁂⁃⁄⁅⁆⁇⁈⁉⁊⁋⁌⁍⁎⁏⁐⁑⁒⁓⁔⁕⁖⁗⁘⁙⁚⁛⁜"""
length = ""
temporary_memory = []
persistent_memory = []
find_word = ""
script = ""
compiled = []
indexx = []
gs = []





def start():
  global script_be
  global text
  global length
  global find_word
  print("Hello and welcome to XSS SYS.")
  print("1.encrypt")
  print("2.decrypt")
  input_xss = int(input("your choice(1/2)"))
  if input_xss == 1:
    length = int(input("length:"))
    find_word = input("Enter the text to be encrypted:")
    script_produce()
  elif input_xss == 2:
    script_be = input("Enter script:")
    text = input("Enter password:")
    bracket()


#decode
def bracket():
  global indexx_k
  for  textFor in text:
    if textFor == ",":
      permanent_memory.append("".join(temporary_memory))
      temporary_memory.clear()
    else:
      temporary_memory.append(textFor)
  permanent_memory.append("".join(temporary_memory))
  temporary_memory.clear()
  decode()
def decode():
  global indexx_k
  for line_f in permanent_memory:
    satirr_f = line_f
    indexx_k.append("".join(indexx_g))
    indexx_g.clear()
    for harf_f in satirr_f:
      indexx_g.append("".join(str(alphabet.index(harf_f))))
  indexx_k.append("".join(indexx_g))
  indexx_g.clear()
  indexx_k = [x for x in indexx_k if x.strip() != ""]
  find()
def find():
  for sds in indexx_k:
    conclusion.append(script_be[int(sds)])  
  print("".join(conclusion))

#encode
def script_produce():
  global script
  global indexx
  indexx.clear()
  script = "".join(secrets.choice(utf8) for _ in range(length))
  index()
def index():
  global indexx
  for text in find_word:
    if text in script:
      indexx.append(str(script.index(text)))
    else:
      script_produce()
      return
  encode()
def encode():
  global compiled
  for index_satir in indexx:
    indexx_satir = index_satir
    compiled.append("".join(gs))
    gs.clear()
    for  index_harf in indexx_satir:
      gs.append(alphabet[int(index_harf)])
  compiled.append("".join(gs))
  gs.clear()
  compiled = [x for x in compiled if x.strip() != ""]
  print(script)
  print(",".join(compiled))



start()