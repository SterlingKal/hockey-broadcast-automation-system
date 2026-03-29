Attribute VB_Name = "Module1"
Public interval As Date
Sub start_timer()

    If Range("D18").Value = 0 Then Exit Sub

    Range("D18") = Range("D18") - TimeValue("00:00:01")
    
    If Range("I17").Value <> 0 Then
        Range("I17") = Range("I17") - TimeValue("00:01:00")
    End If
    
    interval = Now + TimeValue("00:00:01")

    Application.OnTime interval, "start_timer"

End Sub
Sub start_timer_pp()
    
    If Range("I17").Value = 0 Then Exit Sub

    Range("I17") = Range("I17") - TimeValue("00:00:01")
    
    interval = Now + TimeValue("00:00:01")

    Application.OnTime interval, "start_timer"

End Sub
Sub stop_timer()

    Application.OnTime EarliestTime:=interval, Procedure:="start_timer", Schedule:=False

End Sub
Sub stop_timer_pp()

    Application.OnTime EarliestTime:=interval, Procedure:="start_timer_pp", Schedule:=False

End Sub
Sub reset_timer()

    Range("D18").Value = "00:20:00"

End Sub
Sub reset_timer_ot()

    Range("D18").Value = "00:05:00"

End Sub
Sub sub_min()

    If Range("D18").Value >= TimeValue("00:01:00") Then
    
        Range("D18").Value = Range("D18").Value - TimeValue("00:01:00")
    
    Else:
    
        Range("D18") = TimeValue("00:00:00")
    
    End If

End Sub
Sub sub_min_pp()

    If Range("I17").Value <> "" Then
    
        If Range("I17").Value >= TimeValue("01:00:00") Then
    
            Range("I17").Value = Range("I17").Value - TimeValue("01:00:00")
        
        End If
    
    Else:
    
        Range("I17") = TimeValue("00:00:00")
    
    End If

End Sub
Sub add_min()

        If Range("D18").Value <= TimeValue("00:19:00") Then
    
        Range("D18").Value = Range("D18").Value + TimeValue("00:01:00")
    
    Else:
    
        Range("D18") = TimeValue("00:20:00")
    
    End If

End Sub
Sub add_min_pp()

    If Range("I17").Value <> "" And Range("I17").Value <> "" Then
    
        Range("I17").Value = Range("I17").Value + TimeValue("01:00:00")
    
    End If

End Sub
Sub sub_five_sec()

    If Range("D18").Value >= TimeValue("00:00:05") Then
    
        Range("D18").Value = Range("D18").Value - TimeValue("00:00:05")
    
    Else:
    
        Range("D18") = TimeValue("00:00:00")
    
    End If

End Sub
Sub sub_five_sec_pp()

    If Range("I17").Value <> "" And Range("I17").Value >= TimeValue("00:05:00") Then
    
        Range("I17").Value = Range("I17").Value - TimeValue("00:05:00")
    
    Else:
    
        Range("I17") = TimeValue("00:00:00")
    
    End If

End Sub
Sub add_five_sec()

    If Range("D18").Value <= TimeValue("00:19:55") Then
    
        Range("D18").Value = Range("D18").Value + TimeValue("00:00:05")
    
    Else:
    
        Range("D18") = TimeValue("00:20:00")
    
    End If

End Sub
Sub add_five_sec_pp()

    If Range("I17").Value <> "" Then
    
        Range("I17").Value = Range("I17").Value + TimeValue("00:05:00")
    
    End If

End Sub
Sub sub_one_sec()

    If Range("D18").Value >= TimeValue("00:00:01") Then
    
        Range("D18").Value = Range("D18").Value - TimeValue("00:00:01")
    
    Else:
    
        Range("D18") = TimeValue("00:00:00")
    
    End If

End Sub
Sub sub_one_sec_pp()

    If Range("I17").Value >= TimeValue("00:01:00") Then
    
        Range("I17").Value = Range("I17").Value - TimeValue("00:01:00")
    
    Else:
    
        Range("I17") = TimeValue("00:00:00")
    
    End If

End Sub
Sub add_one_sec()

    If Range("D18").Value <= TimeValue("00:19:59") Then
    
        Range("D18").Value = Range("D18").Value + TimeValue("00:00:01")
    
    Else:
    
        Range("D18") = TimeValue("00:20:00")
    
    End If

End Sub
Sub add_one_sec_pp()

    If Range("I17").Value <> "" Then
    
        Range("I17").Value = Range("I17").Value + TimeValue("00:01:00")
    
    End If

End Sub
Sub add_away_goal()

    Range("D15") = Range("D15") + 1

End Sub
Sub add_away_sog()

    Range("G15") = Range("G15") + 1

End Sub
Sub sub_away_goal()

    If Range("D15").Value >= 1 Then
    
        Range("D15") = Range("D15") - 1
        
    Else:
    
        Range("D15") = 0
        
    End If

End Sub
Sub sub_away_sog()

    If Range("G15").Value >= 1 Then
    
        Range("G15") = Range("G15") - 1
        
    Else:
    
        Range("G15") = 0
        
    End If

End Sub
Sub add_home_goal()

    Range("D16") = Range("D16") + 1

End Sub
Sub add_home_sog()

    Range("G16") = Range("G16") + 1

End Sub
Sub sub_home_goal()

    If Range("D16").Value >= 1 Then
    
        Range("D16") = Range("D16") - 1
        
    Else:
    
        Range("D16") = 0
        
    End If

End Sub
Sub sub_home_sog()

    If Range("G16").Value >= 1 Then
    
        Range("G16") = Range("G16") - 1
        
    Else:
    
        Range("G16") = 0
        
    End If

End Sub
Sub first()

    Range("D17") = "1ST"
    
End Sub
Sub second()

    Range("D17") = "2ND"
    
End Sub
Sub third()

    Range("D17") = "3RD"
    
End Sub
Sub overtime()

    Range("D17") = "OT"
    
End Sub
Sub shootout()

    Range("D17") = "SO"
    
End Sub
Sub away_pp()
    
    ActiveSheet.Shapes("TextBox 17").TextFrame.Characters.Font.Color = RGB(255, 255, 0)
    ActiveSheet.Shapes("TextBox 20").TextFrame.Characters.Font.Color = RGB(255, 255, 255)
    
    ActiveSheet.Shapes("TextBox 13").TextFrame.Characters.Text = Range("I18").Value
    
    Range("I17").Value = "02:00:00"
    
    Application.Wait Now + TimeValue("00:00:01")
    
    Range("B12:G12").Interior.Color = RGB(45, 41, 38)

End Sub
Sub home_pp()

    ActiveSheet.Shapes("TextBox 20").TextFrame.Characters.Font.Color = RGB(255, 255, 0)
    ActiveSheet.Shapes("TextBox 17").TextFrame.Characters.Font.Color = RGB(255, 255, 255)
    
    ActiveSheet.Shapes("TextBox 13").TextFrame.Characters.Text = Range("I19").Value
    
    Range("I17").Value = "02:00:00"
    
    Application.Wait Now + TimeValue("00:00:01")
    
    Range("B12:G12").Interior.Color = RGB(0, 48, 87)

End Sub
Sub two_min_pp()
    
    If Range("B12").Interior.Color = Range("A1").Interior.Color Then Exit Sub
    
    Range("I17").Value = "02:00:00"

End Sub
Sub four_min_pp()

    If Range("B12").Interior.Color = Range("A1").Interior.Color Then Exit Sub
    
    Range("I17").Value = "04:00:00"

End Sub
Sub five_min_pp()

    If Range("B12").Interior.Color = Range("A1").Interior.Color Then Exit Sub
    
    Range("I17").Value = "05:00:00"

End Sub
Sub end_pp()

    ActiveSheet.Shapes("TextBox 17").TextFrame.Characters.Font.Color = RGB(255, 255, 255)
    ActiveSheet.Shapes("TextBox 20").TextFrame.Characters.Font.Color = RGB(255, 255, 255)
    
    ActiveSheet.Shapes("TextBox 13").TextFrame.Characters.Text = Range("I20").Value
    
    Range("I17").Value = ""
    
    Application.Wait Now + TimeValue("00:00:01")
    
    sourceColor = Range("A1").Interior.Color
    
    Range("B12:G12").Interior.Color = sourceColor

End Sub
Sub start_so()

    Dim cell As Range
    For Each cell In Range("B12:G12")
        cell.Interior.Color = RGB(0, 48, 87)
    Next cell

End Sub
