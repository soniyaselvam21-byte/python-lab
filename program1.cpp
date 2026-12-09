#include<stdio.h>
#include<string.h>
int main()
{
	char str[100];
	int i,j,length,Palindrome;
	printf("Enter a string:");
	scanf("%s",str);
	length=strlen(str);
	Palindrome=1;
	for(i=0,j=length-1;i<j;i++,j--)
	{
		if(str[j])
	{
	Palindrome=0;
	break;
}

