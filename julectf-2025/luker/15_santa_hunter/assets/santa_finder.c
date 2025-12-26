
void santa_finder(int param_1)

{
  int iVar1;
  
  greet_user(param_1);
  iVar1 = play_game(param_1);
  if (iVar1 == 0) {
    sendln(param_1,"Better luck next time!\n");
  }
  else {
    sendln(param_1,"You found me!\n");
  }
  close(param_1);
  return;
}

