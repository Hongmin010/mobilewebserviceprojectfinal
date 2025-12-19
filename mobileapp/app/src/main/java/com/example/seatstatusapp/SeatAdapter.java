package com.example.seatstatusapp;

import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.TextView;

import androidx.annotation.NonNull;
import androidx.recyclerview.widget.RecyclerView;

import java.util.List;

public class SeatAdapter extends RecyclerView.Adapter<SeatAdapter.VH> {

    private final List<SeatItem> items;

    public SeatAdapter(List<SeatItem> items) {
        this.items = items;
    }

    @NonNull
    @Override
    public VH onCreateViewHolder(@NonNull ViewGroup parent, int viewType) {
        View v = LayoutInflater.from(parent.getContext()).inflate(R.layout.item_seat, parent, false);
        return new VH(v);
    }

    @Override
    public void onBindViewHolder(@NonNull VH holder, int position) {
        SeatItem s = items.get(position);
        holder.txtSeatId.setText(s.seatId);
        String st = s.state == null ? "UNKNOWN" : s.state;
        if ("OCCUPIED".equalsIgnoreCase(st)) st = "🟥 OCCUPIED";
        else if ("EMPTY".equalsIgnoreCase(st)) st = "🟩 EMPTY";
        holder.txtState.setText(st);
    }

    @Override
    public int getItemCount() {
        return items.size();
    }

    static class VH extends RecyclerView.ViewHolder {
        final TextView txtSeatId;
        final TextView txtState;

        VH(@NonNull View itemView) {
            super(itemView);
            txtSeatId = itemView.findViewById(R.id.txtSeatId);
            txtState = itemView.findViewById(R.id.txtState);
        }
    }
}
