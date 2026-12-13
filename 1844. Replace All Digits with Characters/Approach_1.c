#include <string.h>

char* replaceDigits(char* s) {
    int si = 1 , size = strlen(s);
    while (si < size){
        int value = s[si-1] - 48;
        s[si] += value;
        si += 2;
    }

    return s;
}