#!/bin/env python3
from os import sys

def out_line(n : int, c : chr):
    for i in range(0, n):
        print(c, end = '')

def output(depth : int):
    print("#include<stdlib.h>")
    print("#include<stdio.h>")
    print("int main(){")
    print("char* p = malloc(sizeof(char));")
    print("*p = 'A';\n char** level0 = malloc(sizeof(char*));\n level0 = &p;\n")
    n = 0
    z = 0
    x = 0
    y = 0
        
    for i in range(3,depth):
        n = i
        z = i - 3
        x = i - 2
        y = i - 1
        print(f"char", end = '')
        out_line(i, '*')
        print(f" level{x} = malloc(sizeof(char", end ='')
        out_line(y, '*')
        print(f"));\nlevel{x} = &level{z};")
    print(f"printf(\"%c\", ", end ='')
    out_line(n,'*')
    print(f"level{x});")
    print("return(0);\n}")

def main():
    if (len(sys.argv) < 2):
        print("usage :\n./gen_setrees.py {pointer_depth} > out.c")
        print("try big numbers like 10000, the purpose is to grow insaynly big AST")
        print("and stress test the compiler.")
        exit(1);
    output(int(sys.argv[1]))
    

if(__name__ == "__main__"):
    main()
