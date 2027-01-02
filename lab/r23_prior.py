"""Predict the arguments, not the word order. Designers receive only a public premise."""
from r22_live import *
from cloud11 import cloud
from guard11 import guard
R23=root('r23')
def tasks23():
    common="""Independent fictional spelling exercise. No external tools or actions. Two desks plan to exchange short messages. You only know their public project sentence. Predict 24 likely multiword concepts that deserve a single sign in their private shared language. Prefer frequently reused specific content, relations and actions over boilerplate. No personal names or numerical values. Each concept should be a plain phrase, reusable fragment or short predicate of 2 to 7 words. For each give two mnemonic cues, one short character from any script familiar to you and one short spoken syllable, with their actual source languages or script names. Cues may just suggest values. They need not translate. Return only 24 lines without numbering. Use this exact format: concept|cue|source language|syllable|source language.
Project:
"""
    return [dict(id=f'terms{i}',prompt=common+j["prior"],out=R23/'prior'/f'{i}.json') for i,j in enumerate(get(O/'practice.json'))]
def collect23():
    guard('r23 predict concepts')
    cloud(tasks23(),'concept23',group='fresh')
if __name__=="__main__":collect23()
