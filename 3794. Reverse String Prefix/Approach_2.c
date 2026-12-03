char* reversePrefix(char* s, int k) {
    int si = 0;
    int ei = k - 1;
    while(si < ei){
        char temp = s[si];
        s[si] = s[ei];
        s[ei] = temp;
        si++;
        ei--;
    }
    return s;
}