void greet_user(int param_1)

{
  int iVar1;
  uint uVar2;
  char *__nptr;
  ssize_t sVar3;
  long in_FS_OFFSET;
  undefined1 local_38 [40];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  __nptr = malloc(0x400);
  sendln(param_1,&DAT_00402070);
  iVar1 = recv_line(param_1,__nptr,0x400);
  if (0 < iVar1) {
    uVar2 = atoi(__nptr);
    printf("Received %d bytes\n",(ulong)uVar2);
    sendln(param_1,&DAT_004020ca);
    sVar3 = recv(param_1,local_38,(long)(int)uVar2,0);
    if ((int)sVar3 < 1) goto LAB_00401648;
    sendln(param_1,"Hello: ");
    sendln(param_1,local_38);
    sendln(param_1,"\n");
  }
  free(__nptr);
  print_intro(param_1);
LAB_00401648:
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return;
}