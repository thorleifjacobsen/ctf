void load_flag_to_location(undefined4 param_1)

{
  FILE *__stream;
  
  __stream = popen("cat flag.txt","r");
  if (__stream == (FILE *)0x0) {
    puts("Flag file not found");
  }
  else {
    fgets(location,0x80,__stream);
    fclose(__stream);
    play_game(param_1);
  }
  return;
}
