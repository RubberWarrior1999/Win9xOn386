"""Memoize the unchanged byte qualifier for immutable PE inputs; no weaker checks."""
import ast,copy
from collections import OrderedDict

def wrap(original,source_node):
 # The original qualifier reads only words[51:59]. Other snapshot state is
 # independently checked by each caller and must not enter this byte cache.
 refs=[n for n in ast.walk(source_node) if isinstance(n,ast.Name) and n.id=='words']
 subs=[n for n in ast.walk(source_node) if isinstance(n,ast.Subscript) and isinstance(n.value,ast.Name) and n.value.id=='words']
 assert len(refs)==len(subs)==1
 sl=subs[0].slice
 assert isinstance(sl,ast.Slice) and ast.literal_eval(sl.lower)==51 and ast.literal_eval(sl.upper)==59 and sl.step is None
 cache=OrderedDict();owners={};stats={'hits':0,'misses':0}
 def fingerprint(pe,address,base,words):
  # Caller contract: PE bytes/sections/relocations are not mutated while used.
  owners[id(pe)]=pe;key=(id(pe),address,base,tuple(words[51:59]))
  if key in cache:
   stats['hits']+=1;cache.move_to_end(key)
  else:
   stats['misses']+=1;cache[key]=original(pe,address,base,words)
   if len(cache)>1024:cache.popitem(last=False)
  return copy.deepcopy(cache[key])
 fingerprint.cache_stats=stats
 return fingerprint
