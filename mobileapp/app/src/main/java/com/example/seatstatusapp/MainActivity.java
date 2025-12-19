package com.example.seatstatusapp;

import androidx.appcompat.app.AppCompatActivity;
import androidx.recyclerview.widget.LinearLayoutManager;
import androidx.recyclerview.widget.RecyclerView;

import android.os.Bundle;
import android.widget.Button;
import android.widget.TextView;

import com.google.gson.Gson;
import com.google.gson.annotations.SerializedName;

import java.io.IOException;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

import okhttp3.OkHttpClient;
import okhttp3.Request;
import okhttp3.Response;

public class MainActivity extends AppCompatActivity {

    private static final String BASE_URL = "http://10.0.2.2:8000";
    private static final String ROOM_ID = "central-3f";
    private static final String TOKEN = "REPLACE_WITH_YOUR_TOKEN";

    private final OkHttpClient client = new OkHttpClient();
    private final Gson gson = new Gson();
    private final ExecutorService executor = Executors.newSingleThreadExecutor();

    private TextView txtStatus;
    private SeatAdapter adapter;
    private final List<SeatItem> items = new ArrayList<>();

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        Button btnLoad = findViewById(R.id.btnLoad);
        txtStatus = findViewById(R.id.txtStatus);

        RecyclerView rv = findViewById(R.id.recyclerView);
        rv.setLayoutManager(new LinearLayoutManager(this));
        adapter = new SeatAdapter(items);
        rv.setAdapter(adapter);

        btnLoad.setOnClickListener(v -> loadSeats());
    }

    private void loadSeats() {
        txtStatus.setText("불러오는 중...");
        executor.execute(() -> {
            String url = BASE_URL + "/api/seats/?room_id=" + ROOM_ID;
            Request req = new Request.Builder()
                    .url(url)
                    .addHeader("Authorization", "Token " + TOKEN)
                    .get()
                    .build();

            try (Response resp = client.newCall(req).execute()) {
                if (!resp.isSuccessful()) {
                    String msg = "HTTP " + resp.code();
                    String body = resp.body() != null ? resp.body().string() : "";
                    runOnUiThread(() -> txtStatus.setText(msg + "\n" + body));
                    return;
                }

                String body = resp.body() != null ? resp.body().string() : "";
                SeatsResponse data = gson.fromJson(body, SeatsResponse.class);

                List<SeatItem> newItems = new ArrayList<>();
                if (data != null && data.results != null) {
                    for (SeatDto s : data.results) {
                        String seatId = s.seatId != null ? s.seatId : "";
                        String state = (s.state != null && s.state.state != null) ? s.state.state : "UNKNOWN";
                        newItems.add(new SeatItem(seatId, state));
                    }
                }

                runOnUiThread(() -> {
                    items.clear();
                    items.addAll(newItems);
                    adapter.notifyDataSetChanged();
                    txtStatus.setText(String.format(Locale.KOREA, "로드 성공 (%d개)", newItems.size()));
                });

            } catch (IOException e) {
                runOnUiThread(() -> txtStatus.setText("네트워크 에러: " + e.getMessage()));
            } catch (Exception e) {
                runOnUiThread(() -> txtStatus.setText("에러: " + e.getMessage()));
            }
        });
    }

    static class SeatsResponse {
        int count;
        List<SeatDto> results;
    }

    static class SeatDto {
        int id;
        @SerializedName("seat_id") String seatId;
        SeatStateDto state;
    }

    static class SeatStateDto {
        String state;
    }
}
