#include<stdio.h>
#include<string.h>
#define MAX 1000
void buildshifttable(char*pattern,int m,int*shifttable){
    for(int i=0;i<max_char;i++){
shifttable[i]=m;
}
for)(int i=0=;i<m-1;i++)
{
    shifttable[pattern[i]]=m-i-1;
}
}
void horspool(char*text,char*pattern){
    int m=strlen(pattern);
    int n=strlen(text);
    int shifttable[max_char];
    buildshifttable(pattern,m,shifttable);
    int i=m-1;
    while(i<n){
        int k=0;
        while(k<m&&pattern[m-1-k]==text[i-k]){
            k++;
        }
        if(k==m){
            printf("Pattern found at index %d\n",i-m+1);
        }
        i+=shifttable[text[i]];
    }
}
int main(){
    char text[MAX],pattern[MAX];
    printf("Enter the text: ");
    fgets(text,MAX,stdin);
    text[strcspn(text,"\n")]='\0';
    printf("Enter the pattern: ");      
    fgets(pattern,MAX,stdin);
    pattern[strcspn(pattern,"\n")]='\0';
   int result = horspool(text,pattern);
    if(result!=-1){
        printf("Pattern found at index %d\n",result);
    }else{
        printf("Pattern not found\n");
    }
    return 0;
}