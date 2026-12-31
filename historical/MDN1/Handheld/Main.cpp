#include <stdio.h>
//#include <iostream.h>
//#include <conio.h>
//#include "StaticMDN.h"
#include "Interface.cpp"
//#include "mainbits.cpp"

int main()
{
/*	StaticMDN A(10);
	int row, col;
	FILE *in;
	int feedback;
	for (row = -16; row < 16; row ++)
		for (col = -16; col < 16; col ++)
			A.putcell(row, col, 1);
	if ((in = fopen("c:\\test.txt", "w")) == NULL)
		return 1;
	A.save(in);
	A.zero();
	fclose(in);
	if ((in = fopen("c:\\test.txt", "r")) == NULL)
		return 1;
	rewind(in);
	feedback = A.load(in);
	A.display(0,0,15,-16,0,0);
	return 0;
/**/
	Interface HUD;
	StaticMDN *ps32slot[12];
	StaticMDN *ps32temp;
	int count, base = 0, keyreturn = 0;
//Initilazation
	while ((base < 2) || (base > 32))
	{
		printf("Initialize in what base (2-32)? ");
		scanf( "%i", &base);
	}
	for (count = 0; count < 12; count++)
	{
		ps32temp = new StaticMDN;
		ps32temp->zero();
		ps32temp->setbase(base);
		ps32slot[count] = ps32temp;
	}
//Main program loop
	while (keyreturn == 0)
	{
		HUD.displayall(ps32slot);
		keyreturn = HUD.dokeyfunctions(ps32slot);
	}
//Clearing memory
//	delete [] ps32slot;
//	for (count = 0; count < 8; count ++)
//	{
//		delete *ps32slot[count];
//		ps32slot[count] = null;
//	}
//End
	return 0;
//*/
}
