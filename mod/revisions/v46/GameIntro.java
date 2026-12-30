package com.mkpatch;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.DialogInterface;
import android.text.SpannableString;
import android.text.Spanned;
import android.text.method.LinkMovementMethod;
import android.text.style.ClickableSpan;
import android.view.View;
import android.widget.TextView;
import android.widget.Toast;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.util.zip.ZipEntry;
import java.util.zip.ZipOutputStream;

/** Startup intro: clickable credits, license notice, local log export. */
public final class GameIntro {
    private static final String REPO="https://github.com/SadEggs/Marblekingdom";
    private static final String[][] LINKS={
        {"Youtube@Lost Marbles","https://www.youtube.com/@lostmarbles2d"},
        {"B站@飞羽yxy","https://space.bilibili.com/3493078478359275"},
        {"B站@_NFD404NFD_","https://space.bilibili.com/3747561118633148"},
        {"Sadeggs","https://github.com/SadEggs"},
        {REPO,REPO}
    };
    private static final String INTRO=
        "游戏原作者：Youtube@Lost Marbles\n"+
        "二创作者（手机端原版）：B站@飞羽yxy\n"+
        "MOD魔改作者：B站@_NFD404NFD_\n"+
        "GitHub：Sadeggs\n\n"+
        "本游戏自制mod版本免费开源，地址："+REPO+"\n"+
        "如果你是从其他平台购买到的，那么你最好赶紧退款，不然你真是个纯纯大沙币，给倒狗亲妈祖坟送钱了。\n\n"+
        "开源协议：MIT-NC（MIT-NoClaude）\n"+
        "① 非商业用途 ② 禁止 Anthropic Claude 系模型抓取或用于训练";

    private final Activity owner;
    private GameIntro(Activity a){owner=a;}

    public static void launch(Activity a){
        try{new GameIntro(a).show();}catch(Throwable ignored){}
    }

    private void show(){
        SpannableString s=new SpannableString(INTRO);
        for(String[] pair:LINKS){
            int i=INTRO.indexOf(pair[0]);
            if(i>=0){
                final String url=pair[1];
                s.setSpan(new ClickableSpan(){
                    public void onClick(View v){
                        try{owner.startActivity(new android.content.Intent(
                            android.content.Intent.ACTION_VIEW,android.net.Uri.parse(url)));}
                        catch(Throwable ignored){}
                    }
                },i,i+pair[0].length(),Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            }
        }
        TextView tv=new TextView(owner);
        tv.setText(s);
        tv.setMovementMethod(LinkMovementMethod.getInstance());
        tv.setHighlightColor(0);           // no ugly selection box
        tv.setTextSize(15);
        int pad=(int)(18*owner.getResources().getDisplayMetrics().density);
        tv.setPadding(pad,pad,pad,pad);
        new AlertDialog.Builder(owner)
            .setTitle("关于本游戏 · MOD 介绍")
            .setView(tv)
            .setPositiveButton("开始游戏",null)
            .setNegativeButton("导出日志",new DialogInterface.OnClickListener(){
                public void onClick(DialogInterface d,int w){export();}
            })
            .show();
    }

    /** Bundles local diagnostics into one zip the user can share manually. */
    private void export(){
        File dir=owner.getExternalFilesDir(null);
        if(dir==null){toast("游戏存储暂不可用");return;}
        File out=new File(dir,"MK_logs_export.zip");
        String[] names={"MK_diag.log","MK_reward41.log","MK_probe.log"};
        try(ZipOutputStream zip=new ZipOutputStream(new FileOutputStream(out))){
            byte[] buf=new byte[8192];
            for(String name:names){
                File f=new File(dir,name);
                if(!f.isFile())continue;
                try(FileInputStream in=new FileInputStream(f)){
                    zip.putNextEntry(new ZipEntry(name));
                    int n;long total=0;
                    while((n=in.read(buf))>0){
                        zip.write(buf,0,n);total+=n;
                        if(total>8L*1024*1024)break;
                    }
                    zip.closeEntry();
                }
            }
        }catch(Exception e){toast("导出失败，未改动原日志");return;}
        toast("已导出 "+out.getName());
    }

    private void toast(String msg){
        try{Toast.makeText(owner,msg,Toast.LENGTH_SHORT).show();}catch(Throwable ignored){}
    }
}
