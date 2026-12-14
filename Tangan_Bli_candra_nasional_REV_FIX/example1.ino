// // بِسْمِ اللهِ الرَّحْمنِ الرَّحِيم   
// // Dengan menyebut Nama ALLAH SWT 

// #include <Dynamixel.h>

// #define DXL_BUS_SERIAL1 1

// // ID untuk semua 28 servo
// word id[28]={5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32};

// // Variabel global
// int speedmax=1023;
// int counter =0;
// int data=0;
// int tanda =0;
// int buttonpin = 13;

// // Array untuk menyimpan posisi aktif dan sebelumnya
// word posready[28];
// word PrevGoalPos[28];

// // Objek Dynamixel (hanya Dxl1 yang digunakan di program asli Anda)
// Dynamixel Dxl1(DXL_BUS_SERIAL1);


// // =========================================================================
// // DATA POSISI SERVO (BLUEPRINT GERAKAN)
// // Tidak ada yang berubah di sini, ini adalah data mentah gerakan Anda
// // =========================================================================
// word posreadyori[28]= {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2045,512,612,212,723,388,412,512,851,779,844,512,336,612,512,512,512};
// word opening_1[28]=   {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2045,512,612,212,723,388,412,512,851,779,844,512,336,355,512,512,608};
// word opening_2[28]=   {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2145,612,612,112,723,388,412,512,851,779,844,512,336,355,612,512,512};
// word opening_3[28]=   {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2245,712,612,72,723,388,412,512,851,709,844,512,336,575,712,512,608};
// word opening_4[28]=   {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2145,612,612,112,723,488,412,512,851,609,844,512,336,355,612,512,608};
// word opening_5[28]=   {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2045,512,612,212,723,518,412,512,851,512,844,512,336,355,512,512,512};
// word opening_6[28]=   {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2045,512,612,212,723,488,412,512,851,709,844,512,336,575,312,512,512};
// word opening_7[28]=   {2048,2048,2065,2046,2302,1774,1475,2612,1745,2340,2060,2045,512,612,212,723,388,412,512,851,779,844,512,336,615,512,512,512};
// word jongsil_1[28]=   {2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2048,412,712,412,780,412,512,362,724,224,828,206,460,572,512,512,512};
// word jongsil_2[28]=   {2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2048,412,712,412,780,412,512,362,724,224,828,206,612,412,512,512,512};
// word jongsil_3[28]=   {2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2048,512,712,312,780,255,512,817,779,112,828,512,460,312,512,512,462};
// word jongsil_4[28]=   {2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2048,512,712,312,780,255,512,817,779,512,828,512,460,612,512,512,462};
// word jongsil_5[28]=   {2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2048,612,612,312,612,244,662,512,800,300,818,196,452,564,512,512,512};
// word jongsil_6[28]=   {2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2048,612,612,312,612,244,662,512,800,300,818,196,612,412,512,512,512};
// word rentang_1[28]=   {2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2145,512,712,442,748,206,441,623,791,224,913,105,364,347,512,382,472};
// word rentang_2[28]=   {2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2195,512,712,712,731,371,234,623,569,426,913,496,364,347,512,412,472};
// word rentang_3[28]=   {2046,2048,2094,2014,2741,1557,1082,3038,1749,2542,2088,2045,512,712,712,731,371,234,623,569,376,913,496,364,612,512,512,472};
// word rentang_4[28]=   {2060,2048,2120,2014,2673,1690,1252,2882,1823,2492,2102,1973,512,582,312,818,276,401,583,800,233,919,111,677,660,512,682,472};
// word rentang_5[28]=   {2060,2048,2120,2014,2673,1690,1252,2882,1823,2492,2102,1898,512,312,312,653,293,401,790,598,455,528,111,677,660,512,612,472};
// word rentang_6[28]=   {2060,2048,2120,2014,2673,1690,1252,2882,1823,2492,2102,1823,512,312,312,653,293,401,790,648,455,528,111,412,660,512,512,472};
// word sembah_11[28]=   {2060,2048,2052,2014,2502,1584,1227,2882,1647,2435,2047,2048,512,512,512,800,210,400,624,830,194,799,225,347,677,512,512,462};


// // =========================================================================
// // BAGIAN BARU: "PLAYLIST" UNTUK SETIAP BABAK TARIAN
// // Kita kelompokkan setiap gerakan dan durasinya di sini.
// // =========================================================================

// // Playlist untuk Babak 1: Gerakan Pembuka
// const int JUMLAH_GERAKAN_PEMBUKA = 7;
// word* urutanGerakanPembuka[JUMLAH_GERAKAN_PEMBUKA] = {opening_1, opening_2, opening_3, opening_4, opening_5, opening_6, opening_7};
// int durasiGerakanPembuka[JUMLAH_GERAKAN_PEMBUKA] = {10000, 9000, 9000, 9000, 9000, 9000, 9000};

// // Playlist untuk Babak 2: Gerakan Jongkok Silat
// const int JUMLAH_GERAKAN_JONGSIL = 6;
// word* urutanGerakanJongsil[JUMLAH_GERAKAN_JONGSIL] = {jongsil_1, jongsil_2, jongsil_3, jongsil_4, jongsil_5, jongsil_6};
// int durasiGerakanJongsil[JUMLAH_GERAKAN_JONGSIL] = {8000, 5000, 7000, 6000, 8000, 6000};

// // Playlist untuk Babak 3: Gerakan Rentang Tangan
// const int JUMLAH_GERAKAN_RENTANG = 6;
// word* urutanGerakanRentang[JUMLAH_GERAKAN_RENTANG] = {rentang_1, rentang_2, rentang_3, rentang_4, rentang_5, rentang_6};
// int durasiGerakanRentang[JUMLAH_GERAKAN_RENTANG] = {10000, 9000, 9000, 9000, 9000, 9000};

// // Playlist untuk Babak 4: Gerakan Sembah
// const int JUMLAH_GERAKAN_SEMBAH = 2;
// word* urutanGerakanSembah[JUMLAH_GERAKAN_SEMBAH] = {sembah_11, sembah_11};
// int durasiGerakanSembah[JUMLAH_GERAKAN_SEMBAH] = {12000, 12000};


// // =========================================================================
// // FUNGSI BARU: "PEMUTAR MUSIK" UNTUK GERAKAN
// // Fungsi ini akan memainkan playlist yang kita berikan.
// // =========================================================================
// void jalankanUrutanGerakan(word* urutan[], int durasi[], int jumlahGerakan, int jedaAntarGerakan = 0) {
//   // Hanya ada SATU perulangan di sini untuk memainkan seluruh playlist
//   for (int i = 0; i < jumlahGerakan; i++) {
//     // Panggil MotionPagePlay dengan data dari playlist
//     MotionPagePlay(urutan[i], durasi[i], jedaAntarGerakan);
//   }
// }

// // =========================================================================
// // FUNGSI SETUP
// // =========================================================================
// void setup() {  
//   pinMode(BOARD_LED_PIN, OUTPUT);
//   Serial2.begin(38400);
//   Serial3.begin(38400);
  
//   // Inisialisasi posisi awal
//   for (int i=0; i<28; i++) {
//     PrevGoalPos[i] = posreadyori[i];
//   }
    
//   // Inisialisasi Dynamixel
//   Dxl1.begin(3);
//   Dxl1.setPacketType(DXL_PACKET_TYPE2);
//   for (int i=15; i<28; i++) { // Hanya untuk servo lengan/kepala
//     Dxl1.jointMode(id[i]);
//   }
  
//   pinMode(buttonpin,INPUT);

//   // Gerakan awal ke posisi siap
//   MotionPagePlay(posreadyori, 5000, 0);
//   delay(100);  
  
//   // Otomatis mulai tarian untuk demo
//   tanda = 1; 
// }


// // =========================================================================
// // FUNGSI LOOP UTAMA (SEKARANG JAUH LEBIH SIMPEL)
// // =========================================================================
// void loop() 
// {
//   if (tanda == 1) {
//     // Babak 1: Mainkan gerakan pembuka
//     jalankanUrutanGerakan(urutanGerakanPembuka, durasiGerakanPembuka, JUMLAH_GERAKAN_PEMBUKA);
    
//     // Babak 2: Mainkan gerakan jongkok silat
//     jalankanUrutanGerakan(urutanGerakanJongsil, durasiGerakanJongsil, JUMLAH_GERAKAN_JONGSIL);
    
//     // Babak 3: Mainkan gerakan rentang tangan
//     jalankanUrutanGerakan(urutanGerakanRentang, durasiGerakanRentang, JUMLAH_GERAKAN_RENTANG);
    
//     // Babak 4: Mainkan gerakan sembah
//     jalankanUrutanGerakan(urutanGerakanSembah, durasiGerakanSembah, JUMLAH_GERAKAN_SEMBAH);

//     // Setelah semua selesai, hentikan perulangan agar tidak mengulang
//     tanda = 0; 
//   }
// }


// // =========================================================================
// // FUNGSI MotionPagePlay (MESIN GERAKAN)
// // Tidak ada yang diubah di sini.
// // =========================================================================
// void MotionPagePlay(word * wGoalPos, word wTimeMill, word wPauseTime)
// {
//   delay(wPauseTime);
//   word wNumOfStep = wTimeMill / 28;
//   word wCount;
//   int i = 0;
//   int j = 1;
//   word GoalPos[28]; // Dideklarasikan di dalam fungsi

//   // Mengisi paket perintah hanya untuk servo yang relevan (lengan/kepala)
//   word SyncPage2[39];
//   for(int k=0; k<13; k++){
//     SyncPage2[k*3] = id[k+15];
//     SyncPage2[k*3+2] = speedmax;
//   }

//   for (wCount = 0; wCount < wNumOfStep; wCount++) {
//     for (i = 0; i<28; i++) {
//       if(wGoalPos[i] > PrevGoalPos[i])
//         GoalPos[i] = PrevGoalPos[i] + (wGoalPos[i] - PrevGoalPos[i]) * wCount / wNumOfStep;
//       else
//         GoalPos[i] = PrevGoalPos[i] - (PrevGoalPos[i] - wGoalPos[i]) * wCount / wNumOfStep;
//     }
    
//     // Memasukkan data posisi ke dalam paket perintah
//     i = 15; // Mulai dari servo ke-15 (ID 16)
//     for(j = 1; j<=39; j+=3){
//       SyncPage2[j] = GoalPos[i];
//       i++; 
//     }
    
//     Dxl1.setPacketType(DXL_PACKET_TYPE2);
//     Dxl1.syncWrite(30,2, SyncPage2, 39); 
//   }
  
//   for (i = 0; i<28; i++) {
//     PrevGoalPos[i] = wGoalPos[i];
//   }
// }
