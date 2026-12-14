//ِسْمِ اللهِ الرَّحْمنِ الرَّحِيم   
// Dengan menyebut Nama ALLAH SWT 

#define DXL_BUS_SERIAL1 1
//#define DXL_BUS_SERIAL3 3  //Dynamixel on Serial3(USART3)  <-OpenCM 485EXP
/* Dynamixel ID defines */
// i ID servo evvi
word id[28]={5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32};
int speed=0; 
int speedmax=1023;
// int ready[28]; // Dihapus karena tidak digunakan
int goal=512;
int counter =0;
int data=0;
int dc=0;
//int hit=0;
int tanda =0;
int buttonpin = 13;
int buttonstate =0;
int stoptari = 409;
int stopjalan = 449;


////////////////////////////////////////////// DERAJAT KAKI/////////////////////////////////////////
//ROBOT 1
//posisi Ready
//       id             5     6   7    8    9   10    11   12   13   14   15    16  17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32
//                      0     1   2    3    4    5    6    7    8    9   10    11  12  13  14  15  16  17  18  19  20  21  22  23  24  25  26  27
word posreadyori[28]= {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2045,512,612,212,723,388,412,512,851,779,844,512,336,612,512,512,512};
//       id            5     6   7    8    9   10   11   12   13   14   15    16   17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32
//                     0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25  26  27
word posready  [28] = {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2045,512,612,212,723,388,412,512,851,779,844,512,336,612,512,512,512};
////       id              5     6   7    8    9    10   11   12   13   14   15   16   17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32
//                         0     1   2    3    4    5    6    7    8    9   10    11   12  13  14  15  16  17  18  19  20  21  22  23  24  25  26  27
word opening_1[28]=       {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2045,512,612,212,723,388,412,512,851,779,844,512,336,355,512,512,608};
word opening_2[28]=       {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2145,612,612,112,723,388,412,512,851,779,844,512,336,355,612,512,512};
word opening_3[28]=       {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2245,712,612,72,723,388,412,512,851,709,844,512,336,575,712,512,608};
word opening_4[28]=       {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2145,612,612,112,723,488,412,512,851,609,844,512,336,355,612,512,608};
word opening_5[28]=       {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2045,512,612,212,723,518,412,512,851,512,844,512,336,355,512,512,512};
word opening_6[28]=       {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2045,512,612,212,723,488,412,512,851,709,844,512,336,575,312,512,512};
word opening_7[28]=       {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2045,512,612,212,723,388,412,512,851,779,844,512,336,615,512,512,512};

word jongsil_1  [28]={2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2048,412,712,412,780,412,512,362,724,224,828,206,460,572,512,512,512}; //nunduk
word jongsil_2  [28]={2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2048,412,712,412,780,412,512,362,724,224,828,206,612,412,512,512,512}; //nunduk
word jongsil_3  [28]={2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2048,512,712,312,780,255,512,817,779,112,828,512,460,312,512,512,462};
word jongsil_4  [28]={2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2048,512,712,312,780,255,512,817,779,512,828,512,460,612,512,512,462};
word jongsil_5  [28]={2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2048,612,612,312,612,244,662,512,800,300,818,196,452,564,512,512,512}; //nunduk
word jongsil_6  [28]={2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2048,612,612,312,612,244,662,512,800,300,818,196,612,412,512,512,512}; //nunduk

word rentang_1  [28]={2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2145,512,712,442,748,206,441,623,791,224,913,105,364,347,512,382,472}; //nunduk
word rentang_2  [28]={2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2195,512,712,712,731,371,234,623,569,426,913,496,364,347,512,412,472};
word rentang_3  [28]={2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2045,512,712,712,731,371,234,623,569,376,913,496,364,612,512,512,472};
word rentang_4  [28]={2060,2048,2120,2014,2673,1690,1252,2882,1823,2492,2102,1973,512,582,312,818,276,401,583,800,233,919,111,677,660,512,682,472};
word rentang_5  [28]={2060,2048,2120,2014,2673,1690,1252,2882,1823,2492,2102,1898,512,312,312,653,293,401,790,598,455,528,111,677,660,512,612,472};
word rentang_6  [28]={2060,2048,2120,2014,2673,1690,1252,2882,1823,2492,2102,1823,512,312,312,653,293,401,790,648,455,528,111,412,660,512,512,472};

word sembah_11 [28] ={2060,2048,2052,2014,2502,1584,1227,2882,1647,2435,2047,2048,512,512,512,800,210,400,624,830,194,799,225,347,677,512,512,462};


// SYNCPAGE==========================================
word SyncPage1[45]= 
{ 
  // ID, Derajat, Speed
  id[0],0,speedmax,
  id[1],0,speedmax,  
  id[2],0,speedmax,  
  id[3],0,speedmax,  
  id[4],0,speedmax, 
  id[5],0,speedmax,  
  id[6],0,speedmax, 
  id[7],0,speedmax,  
  id[8],0,speedmax, 
  id[9],0,speedmax,  
  id[10],0,speedmax,   
  id[11],0,speedmax,  //bawah (kaki)^ 
  id[12],0,speedmax,  //pinggang
  id[13],0,300,       //
  id[14],0,300        //
};
word SyncPage2[39]=
{
  id[15],0,speedmax,  //
  id[16],0,speedmax,  //
  id[17],0,speedmax,  //
  id[18],0,speedmax,  //
  id[19],0,speedmax,  //
  id[20],0,speedmax,  //
  id[21],0,speedmax,  //
  id[22],0,speedmax,  //
  id[23],0,speedmax,  //
  id[24],0,speedmax,  //tangan^
  id[25],0,speedmax,  //
  id[26],0,speedmax,  //
  id[27],0,speedmax   //kepala^
}; 

word  GoalPos[28], PrevGoalPos[28];
word wGoalPos[28];

Dynamixel Dxl1(DXL_BUS_SERIAL1);

void setup() {  
  pinMode(BOARD_LED_PIN, OUTPUT);
  Serial2.begin(38400);
  Serial3.begin(38400);
  for (int i=0;i<28;i++)
  {
    PrevGoalPos[i]=posready[i];
  }
    // Dynamixel 2.0 Baudrate -> 0: 9600, 1: 57600, 2: 115200, 3: 1Mbps 
  
  Dxl1.begin(3);
  Dxl1.setPacketType(DXL_PACKET_TYPE2);
  for (int i=15;i<28;i++)
  {
    Dxl1.jointMode(id[i]);
  }
  pinMode(buttonpin,INPUT);
  //--------------------------------------------------------------------------------
  if (counter == 0 && data == 0)
 {
    for (int i=0; i <28;i++)
     {
       posready[i]= posreadyori[i];
     }
     MotionPagePlay(posready, 20000, 0);
  }
   delay(100);  
  tanda = 1;
}

void loop() 
{
  awal:  
 
  if (tanda==1)
  {

  /////////////////////////////////////////////////////COUNTER !!!     
    Dxl1.setPacketType(DXL_PACKET_TYPE2);
    SerialUSB.println(data);

    ////////////////////////////////////////////////////////////////////////               START              ///////////////////////////
    /////////////////////////////////////////////////////////////////////////////////////ZONA GerakanAwal///////////////////////////////////////

    if (counter == 0 && data == 0)
    {
      //  Serial3.write (1) ; ///////jongkok  2
      for (int i=0;i<28;i++)
      {
          posready[i]= opening_1[i];
      }
      MotionPagePlay(posready, 10000, 0);
        
      for (int i=0;i<28;i++)
      {
          posready[i]= opening_2[i];
      }
        MotionPagePlay(posready, 9000, 0);
        for (int i=0;i<28;i++)
        {
          posready[i]= opening_3[i];
        }
        MotionPagePlay(posready, 9000, 0);
        for (int i=0;i<28;i++)
        {
          posready[i]= opening_4[i];
        }
        MotionPagePlay(posready, 9000, 0);
          for (int i=0;i<28;i++)
        {
          posready[i]= opening_5[i];
        }
        MotionPagePlay(posready, 9000, 0);
      
        for (int i=0;i<28;i++)
        {
          posready[i]= opening_6[i];
        }
        MotionPagePlay(posready, 9000, 0);
          for (int i=0;i<28;i++)
        {
          posready[i]= opening_7[i];
        }
        MotionPagePlay(posready, 9000, 0);  
          // Serial3.write (2); ////////jongkok1
        for (int i=0;i<28;i++)
        {
          posready[i]= jongsil_1[i];
        }
        MotionPagePlay(posready, 8000, 0);
      
      for (int i=0;i<28;i++)
          {
            posready[i]= jongsil_2[i];
          }
          MotionPagePlay(posready, 5000, 0);
      
      for (int i=0;i<28;i++)
        {
          posready[i]= jongsil_3[i];
        }
        MotionPagePlay(posready, 7000, 0);
    
      for (int i=0;i<28;i++)
        {
          posready[i]= jongsil_4[i];
        }
        MotionPagePlay(posready, 6000, 0);
    
        for (int i=0;i<28;i++)
        {
          posready[i]= jongsil_5[i];
        }
        MotionPagePlay(posready, 8000, 0);
      
        for (int i=0;i<28;i++)
          {
            posready[i]= jongsil_6[i];
          }
          MotionPagePlay(posready, 6000, 0);
          for (int i=0;i<28;i++)
        {
          posready[i]= rentang_1[i];
        }
        MotionPagePlay(posready, 10000, 0);
      
      for (int i=0;i<28;i++)
          {
            posready[i]= rentang_2[i];
          }
          MotionPagePlay(posready, 9000, 0);
    
      for (int i=0;i<28;i++)
        {
          posready[i]= rentang_3[i];
        }
        MotionPagePlay(posready, 9000, 0);
    
      for (int i=0;i<28;i++)
        {
          posready[i]= rentang_4[i];
        }
        MotionPagePlay(posready, 9000, 0);
    
      for (int i=0;i<28;i++)
        {
          posready[i]= rentang_5[i];
        }
        MotionPagePlay(posready, 9000, 0);
    
      for (int i=0;i<28;i++)
        {
          posready[i]= rentang_6[i];
        }
        MotionPagePlay(posready, 9000, 0);
        
        //  Serial3.write (3); ////////jongkok2 
        for (int i=0;i<28;i++)
        {
          posready[i]= sembah_11[i];
        }
        MotionPagePlay(posready, 12000, 0); 
        for (int i=0;i<28;i++)
        {
          posready[i]= sembah_11[i];
        }
        MotionPagePlay(posready, 12000, 0); 
  //    counter = 1; 
      goto awal;   
    } 
  }

}



void MotionPagePlay(word * wGoalPos, word wTimeMill, word wPauseTime)//wgoalpos= derajat servo, wtimemill= waktu eksekusi , wpausetime =delay
{
  delay(wPauseTime);
  word wNumOfStep = wTimeMill / 28;
  word wCount;
  int i = 0;
  int j = 1;
  word wTempGoalPos[28];
  for (wCount = 0; wCount < wNumOfStep; wCount++)
  {
    for (i = 0; i<28; i++)
    {
      if(wGoalPos[i] > PrevGoalPos[i])
        GoalPos[i] = PrevGoalPos[i] + (wGoalPos[i] - PrevGoalPos[i]) * wCount / wNumOfStep;
      else
        GoalPos[i] = PrevGoalPos[i] - (PrevGoalPos[i] - wGoalPos[i]) * wCount / wNumOfStep;
    }
    i=0;
    for(j = 1;j<=45;j+=3){
      SyncPage1[j] = GoalPos[i];
      i++;
    }
    for(j = 1;j<=39;j+=3){
      SyncPage2[j] = GoalPos[i];
      i++; 
    }
    
    Dxl1.setPacketType(DXL_PACKET_TYPE2);
    Dxl1.syncWrite(30,2, SyncPage2, 39); //  

  }
  for (i = 0; i<28; i++)
  {
    PrevGoalPos[i] = wGoalPos[i];
  }
}
