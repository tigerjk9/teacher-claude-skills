import kr.dogfoot.hwplib.object.HWPFile;
import kr.dogfoot.hwplib.reader.HWPReader;
import kr.dogfoot.hwpxlib.object.HWPXFile;
import kr.dogfoot.hwpxlib.writer.HWPXWriter;
import kr.dogfoot.hwp2hwpx.Hwp2Hwpx;

/** 사용: java -cp <classes> Convert 입력.hwp 출력.hwpx */
public class Convert {
    public static void main(String[] a) throws Exception {
        if (a.length != 2) {
            System.err.println("사용: Convert 입력.hwp 출력.hwpx");
            System.exit(2);
        }
        HWPFile from = HWPReader.fromFile(a[0]);
        HWPXFile to = Hwp2Hwpx.toHWPX(from);
        HWPXWriter.toFilepath(to, a[1]);
        System.out.println("변환 완료: " + a[1]);
    }
}
