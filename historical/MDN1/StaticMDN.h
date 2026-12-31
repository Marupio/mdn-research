/* CellBlock
 - Created ?
 - Tested 2004-07-08 - dave approved
 - First division algorithm added 2004-07-24
 - An array of 8 cellrow structures with data access functions
 - Includes operations & carryovers
 */


#include "CellBlock.h"

class StaticMDN
{
public:
//Constructors
	StaticMDN();
	StaticMDN(int base);
//Properties
	int getbase();
	void setbase(int newbase);
//Reading / Editting
	int getcell(int x, int y);
	void putcell(int x, int y, int NewVal);
	void getblock(int bx, int by, CellBlock & cbOut);
	void putblock(int bx, int by, CellBlock & cbIn);
	void zero();
//Ancilliary functions
	int findcolmax(int x);
	int findcolmin(int x);
	int findcolhead(int x);
	int findrowmax(int y);
	int findrowmin(int y);
	int findrowhead(int y);
	void findtotalmax(int xoffset, int yoffset, int &x, int &y, int &mag);
	int finddiagmax();
	int finddiagmin();
	void display(int xmax, int xmin, int ymax, int ymin,
				 int cursorx, int cursory);
	void save( FILE * out );
	int load( FILE * in);
//Shifting operations - directly affect the MDN
	void pan(int xoffset, int yoffset); //shifts in zeros
//Direct operations
	void addcell(int x, int y, int value);
	void addblock(int bx, int by, CellBlock &cbValue);
	void addStaticMDN(StaticMDN &s32value);
	void scalarmultiply(int value);
	void multiplycell(int x, int y, int value);
	void multiplyblock(int bx, int by, CellBlock &cbValue);
	void multiplyStaticMDN(StaticMDN &s32value);
	int dividebruteforce(int maxitterations, int leftdivide,
								StaticMDN &s32value);
	int divideprimitive(int maxitterations, int leftdivide,
							   StaticMDN &s32value);
	int divideintoStaticMDN(int maxitterations, int leftdivide,
		StaticMDN &s32value, int rootx, int rooty);
	void ncarryover(int x, int y, int value);
	void TCOcheck(int x, int y);
	void TCOall(void);
	void TCOx(void);
	void TCOy(void);
	double magnitude(int direction, bool absolute);

private:
	void convert(int coordin, int & bout, int & cout);
	void convertx(int coordin, int & bout, int & cout);
	void converty(int coordin, int & bout, int & cout);
	int unconvert(int bin, int cin);
	int unconvertx(int bin, int cin);
	int unconverty(int bin, int cin);
	void addrowcol(int bx, int by,
		OverRow & orRightCarryOver, OverRow & orTopCarryOver);
	void cascade(int bx, int by, OverRow &orRight,
		OverRow &orTop);
	void shiftright();
	void shiftleft();
	void shiftup();
	void shiftdown();
	int base, maxcx, maxcy, mincx, mincy, maxbx, maxby;
	CellBlock cbBlock[4][4];
};
